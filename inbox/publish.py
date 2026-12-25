"""3-menejer (nashr): ofis tayyorlagan videolarni vaqti kelganda Instagram, YouTube va Telegram'ga joylaydi.

Tayyor videolar: office/ready/<id>.json (ofis workflow'i yozadi):
  {"id", "app": "voila|gotopic", "url": ochiq mp4 havola, "caption", "title", "publish_at": UTC ISO,
   "platforms": ["instagram", "youtube", "telegram"]}
Holat (qaysi platformaga joylandi) shifrlangan state["videos"] da saqlanadi.

Kalitlar (Secrets), har ilova uchun alohida:
  Instagram: IG_TOKEN_VOILA, IG_TOKEN_GOTOPIC
  YouTube:   YT_CLIENT_ID_<APP>, YT_CLIENT_SECRET_<APP>, YT_REFRESH_TOKEN_<APP>
  Telegram:  TG_CHANNEL_<APP> (inbox boti o'sha kanalda admin bo'lishi kerak)
Kaliti yo'q platforma o'tkazib yuboriladi va egasiga bir marta aytiladi.
"hold": "sabab" qo'yilgan video chiqmaydi; 7 kundan eski qolib ketgani ham (ESKI, KECH, ORALIQ pastda).
"""
from __future__ import annotations

import json
import logging
import os
import time
from datetime import datetime, timedelta
from pathlib import Path

import requests

from . import store

log = logging.getLogger("inbox")
ROOT = Path(__file__).resolve().parent.parent
READY = ROOT / "office" / "ready"
# Joylanganlik belgisi: har video+platforma uchun alohida kichik fayl, joylangan zahoti push qilinadi.
# Shifrlangan holat (state.json.enc) parallel ishga tushishlarda to'qnashib yo'qolishi mumkin edi — video 3 marta
# joylangan (2026-12-03). Belgi fayllari nomi takrorlanmaydi, shuning uchun to'qnashmaydi.
POSTED = ROOT / "office" / "posted"
IG = "https://graph.instagram.com/v23.0"
from . import igapi  # noqa: E402
MAX_TRIES = 3
# Kalit uzoq ishlamay turib tiklansa, yig'ilib qolgan o'nlab eski video har yarim soatda bittadan to'kilib ketmasin (2026-12-25):
ESKI = timedelta(days=7)      # shundan ko'p kechikkani o'zi chiqmaydi (fayl joyida qoladi; kerak bo'lsa publish_at yangilanadi)
KECH = timedelta(hours=2)     # shundan ko'p kechikkani — «navbatdan qolgan»
ORALIQ = timedelta(hours=4)   # navbatdan qolganlar orasidagi eng kam vaqt
SHOSHILINCH = 5               # priority shundan katta bo'lsa — egasi «hozir joyla» degan, oraliq kutilmaydi


def _env(name: str) -> str:
    return os.environ.get(name, "").strip()


def ready_items() -> list[dict]:
    out = []
    for f in sorted(READY.glob("*.json")):
        try:
            out.append(json.loads(f.read_text(encoding="utf-8")))
        except ValueError:
            log.warning("Buzilgan fayl: %s", f.name)
    return out


def _live_url(item: dict) -> str:
    """Asosiy havola (jsDelivr@sha) ochilmasa zaxira (raw, media branch) ishlatiladi."""
    for u in (item.get("url"), item.get("url_alt")):
        if not u:
            continue
        try:
            if requests.get(u, headers={"Range": "bytes=0-1"}, timeout=30).status_code in (200, 206):
                return u
        except requests.RequestException:
            pass
    raise RuntimeError("video havolasi ochilmayapti")


def _download(item: dict) -> bytes:
    r = requests.get(_live_url(item), timeout=180)
    r.raise_for_status()
    return r.content


# Instagram 2025-12-18 dan beri postdagi faqat 5 ta hashtagni hisobga oladi; ortiqchasi foydasiz va eski uslub ko'rinadi.
IG_HASHTAG_CAP = 5


def cap_hashtags(text: str, cap: int = IG_HASHTAG_CAP) -> str:
    """Birinchi `cap` ta hashtagni qoldiradi, qolganlarini olib tashlaydi (matnning o'zi o'zgarmaydi)."""
    import re
    seen = 0

    def keep(m: "re.Match[str]") -> str:
        nonlocal seen
        seen += 1
        return m.group(0) if seen <= cap else ""
    out = re.sub(r"(?<![\w&])#[\w\u0400-\u04FF']+", keep, text)
    out = re.sub(r"[ \t]{2,}", " ", out)
    return re.sub(r"[ \t]+\n", "\n", out).rstrip()


# ---------------- platformalar ----------------
# Token bekor qilingan (parol o'zgargan, 190) yoki API bloklangan: bu urinish xatosi emas, kalit yo'qligi kabi.
# LookupError sifatida qaytariladi — urinishlar sarflanmaydi, token yangilangach video o'zi joylanadi (2026-12-11).
_DEAD_AUTH = ("Error validating access token", "\"code\":190", "API access blocked", "Unauthorized")


def _auth_dead(text: str) -> bool:
    return any(k in (text or "") for k in _DEAD_AUTH)


def _business_tokens(own_env: str) -> list[tuple[str, str]]:
    """Boshqa ilovalarning Facebook Business tokenlari (EAA...): bitta biznesdagi bir nechta Instagram akkauntiga
    yetadi. Joylash manzili baribir maqsad akkaunt ID'si (KNOWN_IDS) bo'ladi — boshqa sahifaga tushib qolmaydi.
    Instagram Login tokeni (IGAA...) faqat o'z akkaunti uchun, shuning uchun u olinmaydi (egasi buyrug'i 2026-12-16)."""
    out = []
    for env in igapi.KNOWN_IDS:
        if env == own_env:
            continue
        tok = _env(env)
        if tok and igapi.is_fb(tok):
            out.append((env, tok))
    return out


def _instagram(item: dict) -> str:
    env = f"IG_TOKEN_{item['app'].upper()}"
    own = _env(env)
    tries = ([("o'z tokeni", own)] if own else []) + [(f"{e} (biznes)", t) for e, t in _business_tokens(env)]
    log.info("%s: Instagram tokenlari — %s", item["id"],
             ", ".join(f"{n}: {'EAA' if igapi.is_fb(t) else 'IG'}" for n, t in tries) or "yo'q")
    if not tries:
        raise LookupError(f"{env} yo'q")
    last: Exception | None = None
    for name, token in tries:
        try:
            mid = _ig_post(item, token, env)
            if name != "o'z tokeni":
                log.info("%s: %s orqali joylandi", item["id"], name)
            return mid
        except LookupError as e:
            last = e
            log.warning("%s: %s ishlamadi: %s", item["id"], name, str(e)[:200])
        except RuntimeError as e:
            if name == "o'z tokeni":
                raise
            last = LookupError(f"{name}: {str(e)[:200]}")   # biznes token bu akkauntga yetmasa — kutib turadi
            log.warning("%s: %s", item["id"], last)
    raise last or LookupError(f"{env} yo'q")


def _ig_post(item: dict, token: str, env: str) -> str:
    r = requests.post(igapi.url(token, env, "me/media"), timeout=60, data={
        "access_token": token, "media_type": "REELS", "video_url": _live_url(item),
        "caption": cap_hashtags(item.get("caption", ""))[:2200], "share_to_feed": "true",
        **({"cover_url": item["cover"]} if item.get("cover") else  # hook yozilgan muqova (grid'da ko'rinadi)
           {"thumb_offset": str(int(item["thumb"]))} if item.get("thumb") else {})})   # yoki videoning shu millisekunddagi kadri
    if not r.ok:
        if _auth_dead(r.text):
            raise LookupError(f"{env} yaroqsiz yoki API bloklangan (token yangilansa o'zi joylanadi)")
        raise RuntimeError(f"Instagram {r.status_code}: {r.text[:300]}")
    cid = r.json()["id"]
    for _ in range(60):
        s = requests.get(igapi.url(token, "", cid), timeout=30,
                         params={"access_token": token, "fields": "status_code"}).json()
        if s.get("status_code") == "FINISHED":
            break
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram videoni qabul qilmadi: {s}")
        time.sleep(5)
    else:
        raise TimeoutError("Instagram videoni 5 daqiqada qayta ishlamadi")
    r = requests.post(igapi.url(token, env, "me/media_publish"), timeout=60, data={"access_token": token, "creation_id": cid})
    if not r.ok:
        raise RuntimeError(f"Instagram joylash {r.status_code}: {r.text[:300]}")
    return r.json().get("id", "")


def _youtube(item: dict) -> str:
    app = item["app"].upper()
    cid, sec, ref = _env(f"YT_CLIENT_ID_{app}"), _env(f"YT_CLIENT_SECRET_{app}"), _env(f"YT_REFRESH_TOKEN_{app}")
    if not (cid and sec and ref):
        raise LookupError(f"YT_*_{app} kalitlari yo'q")
    tok = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "client_id": cid, "client_secret": sec, "refresh_token": ref, "grant_type": "refresh_token"})
    tok.raise_for_status()
    hdr = {"Authorization": f"Bearer {tok.json()['access_token']}"}
    content = _download(item)
    title = (item.get("title") or item["id"])[:100]
    meta = {"snippet": {"title": title, "description": item.get("caption", "")[:4900], "categoryId": "27"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}}
    init = requests.post("https://www.googleapis.com/upload/youtube/v3/videos",
                         params={"uploadType": "resumable", "part": "snippet,status"}, timeout=60,
                         headers={**hdr, "X-Upload-Content-Type": "video/mp4",
                                  "X-Upload-Content-Length": str(len(content))}, json=meta)
    if not init.ok:
        raise RuntimeError(f"YouTube {init.status_code}: {init.text[:300]}")
    up = requests.put(init.headers["Location"], data=content, timeout=600,
                      headers={**hdr, "Content-Type": "video/mp4"})
    if not up.ok:
        raise RuntimeError(f"YouTube yuklash {up.status_code}: {up.text[:300]}")
    return up.json().get("id", "")


def _telegram(item: dict) -> str:
    chat = _env(f"TG_CHANNEL_{item['app'].upper()}")
    if (chat or "").lstrip("@").lower() == "apex_trader_uz":
        chat = "@Apexory_AI"  # kanal nomi 2026-12-23 da o'zgardi; sirda eski nom qolgan bo'lishi mumkin
    token = _env("INBOX_BOT_TOKEN")
    if not (chat and token):
        raise LookupError(f"TG_CHANNEL_{item['app'].upper()} yo'q")
    chat_id = int(chat) if chat.lstrip("-").isdigit() else chat
    r = requests.post(f"https://api.telegram.org/bot{token}/sendVideo", timeout=300,
                      data={"chat_id": chat_id, "caption": item.get("caption", "")[:1024],
                            "supports_streaming": "true"},
                      files={"video": (f"{item['id']}.mp4", _download(item), "video/mp4")})
    data = r.json()
    if not data.get("ok"):
        if _auth_dead(str(data.get("description"))):
            raise LookupError("INBOX_BOT_TOKEN yaroqsiz (bot tokeni yangilansa o'zi joylanadi)")
        raise RuntimeError(f"Telegram: {data.get('description')}")
    return str(data["result"]["message_id"])


PLATFORMS = {"instagram": _instagram, "youtube": _youtube, "telegram": _telegram}


_DEFAULT_READY = READY


def _posted_dir() -> Path:
    # Testlar READY ni vaqtinchalik papkaga almashtiradi — belgilar ham o'sha papka ichida qoladi.
    return POSTED if READY == _DEFAULT_READY else READY / ".posted"


def _marker(vid: str, plat: str) -> Path:
    return _posted_dir() / f"{vid}.{plat}"


def _save_marker(vid: str, plat: str, mid: str) -> None:
    import subprocess
    _posted_dir().mkdir(parents=True, exist_ok=True)
    m = _marker(vid, plat)
    m.write_text(f"{mid}\n{store.iso()}\n", encoding="utf-8")
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    git = ["git", "-c", "user.name=inbox-agent", "-c", "user.email=inbox-agent@users.noreply.github.com"]
    subprocess.run(git + ["add", str(m)], cwd=ROOT, check=False)
    subprocess.run(git + ["commit", "-q", "-m", f"nashr: {vid} → {plat} [skip ci]", "--", str(m)], cwd=ROOT, check=False)
    for i in range(4):
        if subprocess.run(git + ["pull", "-q", "--rebase", "--autostash", "-X", "theirs"], cwd=ROOT).returncode == 0 and \
           subprocess.run(git + ["push", "-q"], cwd=ROOT).returncode == 0:
            return
        subprocess.run(git + ["rebase", "--abort"], cwd=ROOT, capture_output=True)
        time.sleep(5 * (i + 1))
    log.warning("Belgi push qilinmadi: %s", m.name)


def _oxirgi_nashr(items: list[dict], vids: dict) -> dict[tuple[str, str], datetime]:
    """Har akkaunt+platformaga oxirgi joylangan vaqt (belgi fayllari va holatdan)."""
    out: dict[tuple[str, str], datetime] = {}
    for item in items:
        for plat in item.get("platforms", list(PLATFORMS)):
            m = _marker(item["id"], plat)
            qator = m.read_text(encoding="utf-8").split("\n") if m.exists() else []
            at = (qator[1] if len(qator) > 1 else "") or ((vids.get(item["id"]) or {}).get(plat) or {}).get("at")
            if at:
                kalit = (item["app"], plat)
                out[kalit] = max(out.get(kalit, store.parse(at)), store.parse(at))
    return out


def _kutadi(item: dict, kech: timedelta, oxirgi: datetime | None, now: datetime) -> bool:
    """Vaqti kelgan bo'lsa ham hozir chiqmaydigan video: «hold» qo'yilgan, juda eski yoki navbatdan qolganlar oralig'i."""
    if item.get("hold") or kech > ESKI:
        return True
    shoshilinch = int(item.get("priority", 0)) >= SHOSHILINCH
    return not shoshilinch and kech > KECH and oxirgi is not None and now - oxirgi < ORALIQ


def publish_due(state: dict) -> list[str]:
    """Vaqti kelgan videolarni joylaydi. Egasiga yuboriladigan qisqa hisobotlar ro'yxatini qaytaradi."""
    notes: list[str] = []
    vids = state.setdefault("videos", {})
    aytilgan = state.setdefault("kalit_yoq", {})  # qaysi akkaunt kaliti haqida egasiga aytilgan
    now = store.now()
    items = ready_items()
    oxirgi = _oxirgi_nashr(items, vids)
    busy: set[str] = set()   # bir ishga tushishda har ilovaga ko'pi bilan bitta video — navbatma-navbat chiqadi
    kalitsiz: set[tuple[str, str]] = set()  # shu ishga tushishda kaliti ishlamagan akkauntlar — qolgan videolari bilan qayta urinilmaydi
    for item in sorted(items, key=lambda i: (-int(i.get("priority", 0)), i["publish_at"], i["id"])):
        app, kech = item["app"], now - store.parse(item["publish_at"])
        if kech < timedelta(0) or app in busy:
            continue
        st = vids.setdefault(item["id"], {})
        if st.get("cancelled"):
            continue
        for plat in item.get("platforms", list(PLATFORMS)):
            cur = st.get(plat) or {}
            if not cur.get("done") and _marker(item["id"], plat).exists():  # boshqa ishga tushish allaqachon joylagan
                mid = _marker(item["id"], plat).read_text(encoding="utf-8").split("\n")[0]
                st[plat] = cur = {"done": True, "id": mid, "at": store.iso()}
            if cur.get("done") or cur.get("tries", 0) >= MAX_TRIES or (app, plat) in kalitsiz:
                continue
            if _kutadi(item, kech, oxirgi.get((app, plat)), now):
                continue
            try:
                mid = PLATFORMS[plat](item)
                st[plat] = {"done": True, "id": mid, "at": store.iso()}
                _save_marker(item["id"], plat, str(mid))
                busy.add(app)
                aytilgan.pop(f"{app}:{plat}", None)
                notes.append(f"📤 {app} · {item['id']} → {plat}: joylandi")
            except LookupError as e:  # kalit yo'q yoki o'lik — xato emas, kutamiz
                kalitsiz.add((app, plat))
                if not cur.get("missing_reported") and f"{app}:{plat}" not in aytilgan:
                    notes.append(f"⏸ {app} → {plat}: {e}. Kalit yangilangach, oxirgi 7 kunlik videolar o'zi chiqa boshlaydi.")
                aytilgan.setdefault(f"{app}:{plat}", store.iso())
                st[plat] = {**cur, "missing_reported": True}
            except Exception as e:  # noqa: BLE001
                tries = cur.get("tries", 0) + 1
                st[plat] = {**cur, "tries": tries, "error": str(e)[:200]}
                notes.append(f"⚠️ {item['id']} → {plat}: xato ({tries}/{MAX_TRIES}): {str(e)[:150]}")
    return notes


# ---------------- statistika (3-menejer tahlili uchun) ----------------
def collect_stats(state: dict) -> None:
    """Instagram'dagi joylangan videolar statistikasini kuniga bir marta yangilaydi."""
    last = state.get("stats_at")
    if last and (store.now() - store.parse(last)).total_seconds() < 20 * 3600:
        return
    items = {i["id"]: i for i in ready_items()}
    for vid, st in state.get("videos", {}).items():
        ig = st.get("instagram") or {}
        if not ig.get("done") or not ig.get("id"):
            continue
        app = items.get(vid, {}).get("app", "")
        token = _env(f"IG_TOKEN_{app.upper()}")
        if not token:
            continue
        try:
            base = requests.get(igapi.url(token, "", ig['id']), timeout=30, params={
                "access_token": token, "fields": "like_count,comments_count"}).json()
            ins = requests.get(igapi.url(token, "", f"{ig['id']}/insights"), timeout=30, params={
                "access_token": token, "metric": "views,saved,shares,reach"}).json()
            vals = {m["name"]: (m.get("values") or [{}])[0].get("value") for m in ins.get("data", [])}
            ig["stats"] = {"likes": base.get("like_count"), "comments": base.get("comments_count"), **vals}
        except Exception as e:  # noqa: BLE001
            log.warning("Statistika olinmadi %s: %s", vid, e)
    state["stats_at"] = store.iso()


def stats_markdown(state: dict) -> str:
    items = {i["id"]: i for i in ready_items()}
    rows = ["| video | ilova | g'oya | joylandi | ko'rish | layk | izoh | saqlash | ulashish |", "|---|---|---|---|---|---|---|---|---|"]
    for vid, st in sorted(state.get("videos", {}).items()):
        it = items.get(vid, {})
        s = (st.get("instagram") or {}).get("stats") or {}
        where = ", ".join(p for p, v in st.items() if isinstance(v, dict) and v.get("done")) or "—"
        rows.append(f"| {vid} | {it.get('app', '')} | {it.get('idea', '')[:60]} | {where} | {s.get('views', '')} | "
                    f"{s.get('likes', '')} | {s.get('comments', '')} | {s.get('saved', '')} | {s.get('shares', '')} |")
    return "\n".join(rows) if len(rows) > 2 else "Hali joylangan video yo'q."


if __name__ == "__main__":  # python -m inbox.publish stats  → office/stats.md uchun (commit qilinmaydi)
    import sys
    if sys.argv[1:] == ["stats"]:
        print(stats_markdown(store.load_state()))
