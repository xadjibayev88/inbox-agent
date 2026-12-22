"""Tezkor izoh javoblari (har 5 daqiqada, modelsiz): ism → Hangul va viktorina postlari.

Holat faylisiz ishlaydi: javob berilganmi — Instagram'dagi replies dan bilinadi.
Asosiy inbox bu izohlarni o'zi javob bermaydi (ikki marta javob bo'lmasligi uchun).
python -m inbox.fast
"""
from __future__ import annotations

import json
import logging
import time
from collections import Counter
from pathlib import Path

from . import hangul, tarjima, variety
from .instagram import Instagram

log = logging.getLogger("inbox")
MAX_PER_RUN = 1      # har aylanishda 1 ta: soatlik 60 limit 2 daqiqada tugab, 58 daqiqa jim turmasin (≈45/soat tekis)
MAX_PER_HOUR = 60    # 180/soatda gotopic.uz API'si bloklandi (2026-12-04) — sekinroq, lekin xavfsiz
MAX_COMMENTS = 3000  # postdagi izohlar sahifalab o'qiladi (oldin faqat birinchi 100 tasi ko'rinardi)
_sent_at: list[float] = []
# 2026-12-16: Live (Standard Access) tokenda izoh/javoblarda username kelmaydi — «javob berganmizmi» tekshiruvi
# ishlamay, bitta izohga har daqiqada qayta javob ketardi. Javob berilgan izohlar shu yerda eslab qolinadi.
_replied: set[str] = set()
REPLIED_FILE = Path(".fast_replied.json")  # workflow uni actions/cache bilan ishlar orasida saqlaydi
REPLIED_KEEP = 50000


def load_replied() -> None:
    try:
        _replied.update(json.loads(REPLIED_FILE.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        pass


def save_replied() -> None:
    REPLIED_FILE.write_text(json.dumps(sorted(_replied)[-REPLIED_KEEP:]), encoding="utf-8")


MAX_PER_AUTHOR = 3   # bitta odamning bitta postdagi izohlariga ko'pi bilan 3 javob (spam himoyasi)
MEDIA = 200  # 15/50 da yangi videolar ism postlarini (qadalgan eskilarini ham) ro'yxatdan chiqarib yubordi (2026-12-17)
VERBOSE = False
DRY = False


def hour_full() -> bool:
    cut = time.time() - 3600
    _sent_at[:] = [t for t in _sent_at if t > cut]
    return len(_sent_at) >= MAX_PER_HOUR


def all_comments(ig: Instagram, media_id: str, fields: str, cap: int = MAX_COMMENTS) -> list[dict]:
    """Postning barcha izohlari (sahifalab, «after» kursori bilan)."""
    out: list[dict] = []
    params = {"fields": fields, "limit": 100}
    while len(out) < cap:
        page = ig._req("GET", f"{media_id}/comments", params=dict(params))
        out += page.get("data", [])
        after = ((page.get("paging") or {}).get("cursors") or {}).get("after")
        if not after or not (page.get("paging") or {}).get("next"):
            break
        params["after"] = after
    return out


TR_BATCH = 15
_tr_skip: set[str] = set()  # tarjimasi chiqmagan izohlar (shu jarayon ichida qayta urinilmaydi)
_round = [0]  # run_once soni: ism va tarjima postlari navbatma-navbat birinchi bo'ladi
REFILL_PAUSE = 600  # soniya: modellar band bo'lsa har daqiqada so'rayvermaymiz
_refill_after = [0.0]
TR_DEADLINE = 90  # soniya: requests timeout har o'qishga qo'llanadi, sekin oqim minutlab osib qo'yardi (2026-12-16)


def _translate_with_deadline(words: dict[str, str]) -> dict | None:
    """tarjima.translate ni alohida oqimda, qat'iy muddat bilan; muddat o'tsa None."""
    import threading
    box: dict = {}
    t = threading.Thread(target=lambda: box.update(r=tarjima.translate(words)), daemon=True)
    t.start()
    t.join(TR_DEADLINE)
    if t.is_alive() or "r" not in box:
        log.warning("tarjima %ds ichida tugamadi yoki xato berdi — o'tkazildi", TR_DEADLINE)
        return None
    return box["r"]


def refill_lines() -> None:
    """Yangi yakunlovchi gaplar (modeldan). Model band bo'lsa javoblar bankdan davom etadi."""
    import threading

    from . import llm
    now = time.time()
    if now < _refill_after[0]:
        return
    _refill_after[0] = now + REFILL_PAUSE

    def job():
        try:
            log.info("yangi javob gaplari: %d ta", variety.refill(llm.ask_json))
        except Exception as e:  # noqa: BLE001
            log.warning("yangi gaplar olinmadi: %s", str(e)[:160])

    t = threading.Thread(target=job, daemon=True)
    t.start()
    t.join(TR_DEADLINE)


def run_translate(ig: Instagram, media_id: str, me: str, budget: int) -> int:
    """«Istalgan so'z» posti: javobsiz izohlar tarjima qilinadi (bitta model so'rovida 15 tagacha)."""
    if budget <= 0 or hour_full():
        return 0
    comments = all_comments(ig, media_id, "id,text,username,replies{username}")
    answered = Counter(c.get("username") for c in comments
                       if any(r.get("username") == me for r in (c.get("replies") or {}).get("data", [])))
    todo = []
    for c in comments:
        who = c.get("username") or c["id"]  # username yo'q bo'lsa hamma bitta «odam» bo'lib qolmasin
        if c["id"] in _replied or c["id"] in _tr_skip or who == me or answered[who] >= MAX_PER_AUTHOR \
                or not (c.get("text") or "").strip():
            continue
        if any(r.get("username") == me for r in (c.get("replies") or {}).get("data", [])):
            continue
        todo.append(c)
        answered[who] += 1
        if len(todo) >= TR_BATCH:  # budjetdan ko'p olamiz: tarjimasi chiqmaganlar o'rniga boshqasi ketadi
            break
    if not todo:
        return 0
    words = {c["id"]: tarjima.word_of(c.get("text") or "") for c in todo}
    tr = _translate_with_deadline({k: w for k, w in words.items() if w})
    if tr is None:  # model osilib qoldi: faqat lug'atdagi so'zlarga javob, qolganlari o'tkaziladi
        tr = {k: {"ko": tarjima.lookup(w), "uz": w} for k, w in words.items() if w and tarjima.lookup(w)}
    sent = 0
    for c in todo:
        t = tr.get(c["id"])
        if t and t.get("ko"):
            text = tarjima.compose(t["uz"], t["ko"])
        elif words[c["id"]] and not t:
            _tr_skip.add(c["id"])  # modellar band: shu izohga qotib qolmay, keyingisiga o'tamiz (qayta ishga tushganda yana urinadi)
            continue
        else:
            text = tarjima.nudge(text=c.get("text") or "")
        if DRY:
            log.info("%s: [sinov] %r → %r", ig.acc["name"], (c.get("text") or "")[:60], text[:80])
            continue
        if hour_full() or sent >= budget:
            break
        try:
            ig.reply({"ref": {"kind": "comment", "id": c["id"]}}, text)
            _replied.add(c["id"])
            sent += 1
            _sent_at.append(time.time())
        except Exception as e:  # noqa: BLE001
            log.warning("%s: tarjima javobi yuborilmadi: %s", ig.acc["name"], str(e)[:200])
    return sent


def run_account(ig: Instagram) -> int:
    me = ig._req("GET", "me", params={"fields": "user_id,username"}).get("username")
    sent = 0
    # Qadalgan (pin) eski postlar ham kirsin: eng ko'p izohli postlar eskilari (2026-12-17)
    media = ig._pages("me/media", {"fields": "id,caption,comments_count", "limit": 50}, MEDIA)
    if VERBOSE:
        log.info("%s (@%s): %d media, trigger postlar: %d", ig.acc["name"], me, len(media),
                 sum(1 for m in media if hangul.fast_post(m.get("caption") or "")))
        for m in sorted(media, key=lambda m: -(m.get("comments_count") or 0))[:8]:
            cap = m.get("caption") or ""
            log.info("  %s izoh=%s tez=%s tarjima=%s | %s", m["id"], m.get("comments_count"), hangul.fast_post(cap),
                     tarjima.is_post(cap), cap[:70].replace("\n", " "))
    # Navbatma-navbat: juft aylanishda ism postlari, toq aylanishda tarjima posti birinchi.
    # Avval tarjima doim oxirida edi va 1 ta budjetni ism posti yeb qo'yardi — tarjima postiga hech javob bormasdi (2026-12-17)
    tr_first = _round[0] % 2 == 1
    media.sort(key=lambda m: tarjima.is_post(m.get("caption") or "") != tr_first)
    for md in media:
        cap = md.get("caption") or ""
        if tarjima.is_post(cap):
            sent += run_translate(ig, md["id"], me, MAX_PER_RUN - sent)
            continue
        if not (hangul.quiz_for(cap) or hangul.is_trigger_post(cap) or hangul.is_kname_post(cap)):
            continue
        comments = all_comments(ig, md["id"], "id,text,username,replies{username}")
        answered = Counter(c.get("username") for c in comments
                           if any(r.get("username") == me for r in (c.get("replies") or {}).get("data", [])))
        log.info("%s: post %s — %d izoh, %d tasiga javob bergan; misol: %s", ig.acc["name"], md["id"], len(comments),
                 sum(answered.values()), json.dumps(comments[:2], ensure_ascii=False)[:400]) if VERBOSE else None
        for c in comments:
            who = c.get("username") or c["id"]  # username yo'q bo'lsa hamma bitta «odam» bo'lib qolmasin
            if c["id"] in _replied or sent >= MAX_PER_RUN or hour_full() or who == me or answered[who] >= MAX_PER_AUTHOR:
                continue
            if any(r.get("username") == me for r in (c.get("replies") or {}).get("data", [])):
                continue
            text = hangul.fast_reply(cap, c.get("text") or "")
            if not text:
                continue
            if DRY:
                log.info("%s: [sinov] %r → %r", ig.acc["name"], (c.get("text") or "")[:60], text[:60])
                continue
            try:
                ig.reply({"ref": {"kind": "comment", "id": c["id"]}}, text)
                _replied.add(c["id"])
                sent += 1
                _sent_at.append(time.time())
                answered[who] += 1
            except Exception as e:  # noqa: BLE001
                log.warning("%s: javob yuborilmadi: %s", ig.acc["name"], str(e)[:200])
    return sent


MAX_DEAD_ROUNDS = 15  # hamma akkaunt shuncha aylanish ketma-ket xato bersa — ish tugaydi, zanjir yangi sirlar bilan qayta boshlaydi
_failed = [0]  # oxirgi aylanishda xato bergan akkauntlar soni


def run_once(accounts: list[Instagram]) -> int:
    _round[0] += 1
    total = 0
    _failed[0] = 0
    for ig in accounts:
        try:
            n = run_account(ig)
            total += n
            if n:
                log.info("%s: %d ta tezkor javob", ig.acc["name"], n)
        except Exception as e:  # noqa: BLE001
            _failed[0] += 1
            log.warning("%s: %s", ig.acc["name"], str(e)[:200])
    return total


def main(argv: list[str] | None = None) -> int:
    """python -m inbox.fast [--loop SONIYA --minutes DAQIQA] — GitHub jadvali ishonchsiz, shuning uchun bitta ish
    ichida uzluksiz aylanadi (har SONIYA da tekshiradi), tugagach workflow o'zini qayta ishga tushiradi."""
    import argparse
    import time

    ap = argparse.ArgumentParser()
    ap.add_argument("--loop", type=int, default=0)
    ap.add_argument("--minutes", type=int, default=0)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    global VERBOSE, DRY
    VERBOSE, DRY = a.verbose or a.dry, a.dry
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = json.loads(Path("config.json").read_text(encoding="utf-8"))
    accounts = [ig for ig in (Instagram(acc) for acc in cfg["instagram"]) if ig.enabled]
    end = time.time() + a.minutes * 60
    load_replied()
    variety.load()
    rounds = sent = dead = 0
    while True:
        if not DRY:
            refill_lines()
        sent += run_once(accounts)
        rounds += 1
        if not DRY:
            variety.save()
            save_replied()  # har aylanishda: ish bekor qilinsa ham ro'yxat yo'qolmasin
        # 2026-12-16: eski (bloklangan) token bilan ish 5 soat 0 javob bilan aylangan — yangi sirni olish uchun qayta boshlash
        dead = dead + 1 if accounts and _failed[0] == len(accounts) else 0
        if dead >= MAX_DEAD_ROUNDS:
            log.warning("barcha akkauntlar %d aylanish xato berdi — ish qayta boshlanadi (yangi tokenlar bilan)", dead)
            break
        VERBOSE = False  # batafsil log faqat birinchi aylanishda
        if not a.loop or time.time() + a.loop > end:
            break
        time.sleep(a.loop)
    log.info("tugadi: %d marta tekshirildi, %d ta javob", rounds, sent)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
