"""Bir marta ishga tushadi: barcha manbalardan yangi xabarlarni yig'adi, javob beradi, jurnalga yozadi.

GitHub Actions har 30 daqiqada ishga tushiradi (.github/workflows/inbox.yml).
"""
from __future__ import annotations

import json
import logging
import os
import sys
from collections import Counter
from datetime import timedelta
from pathlib import Path

import requests

from . import tarjima, brain, digest, hangul, posts, publish, store
from .instagram import Instagram
from .telegram import Telegram
from .youtube import YouTube

log = logging.getLogger("inbox")
ROOT = Path(__file__).resolve().parent.parent


def load_config() -> dict:
    return json.loads((ROOT / "config.json").read_text(encoding="utf-8"))


def dispatch_task(task: str, chat_id) -> str:
    """task.yml workflow'ini ishga tushiradi (Claude Code agenti ishni bajaradi va natijani Telegram'ga yuboradi)."""
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GITHUB_TOKEN")
    if not (repo and token):
        return "GitHub muhiti yo'q — vazifa ishga tushirilmadi."
    r = requests.post(f"https://api.github.com/repos/{repo}/actions/workflows/task.yml/dispatches",
                      headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
                      json={"ref": os.environ.get("GITHUB_REF_NAME", "main"),
                            "inputs": {"task": task[:6000], "chat_id": str(chat_id)}}, timeout=30)
    if r.status_code >= 300:
        return f"Vazifani ishga tushirib bo'lmadi: HTTP {r.status_code} {r.text[:200]}"
    return "Qabul qilindi. Claude agenti ishni boshladi, natijani shu yerga yuboraman."


def handle_owner(tg: Telegram, m: dict, state: dict) -> dict:
    text = m["text"].strip()
    low = text.lower()
    entry = {"category": "egasi", "reply": "", "notify": False, "note": "", "blocked": ""}
    if low.startswith("/qoida"):
        rule = text[len("/qoida"):].strip()
        if rule:
            brain.add_rule(rule)
            entry["reply"] = f"Qoida saqlandi: {rule}"
        else:
            entry["reply"] = "Yozing: /qoida <yangi qoida>"
    elif low.startswith("/holat"):
        entry["reply"] = digest.status_text(state)
    elif low.startswith("/xulosa"):
        entry["reply"] = digest.build(hours=24)
    elif low.startswith("/vazifa"):
        entry["reply"] = dispatch_task(text[len("/vazifa"):].strip(), m["ref"]["chat_id"])
        entry["category"] = "vazifa"
    elif low.startswith("/ofisochir"):
        vid = text[len("/ofisochir"):].strip()
        known = {i["id"] for i in publish.ready_items()}
        if vid in known:
            state.setdefault("videos", {}).setdefault(vid, {})["cancelled"] = True
            entry["reply"] = f"{vid} joylanmaydi (bekor qilindi)."
        else:
            entry["reply"] = "Bunday tayyor video yo'q. /ofis bilan ro'yxatni ko'ring."
    elif low.startswith("/ofis"):
        entry["reply"] = office_status(state)
    elif low.startswith("/postlar"):
        entry["reply"] = posts.listing(state)
    elif low.startswith("/postochir"):
        num = text[len("/postochir"):].strip()
        ok = num.isdigit() and posts.cancel(state, int(num))
        entry["reply"] = f"Post {num} bekor qilindi." if ok else "Bunday navbatdagi post yo'q. /postlar bilan ko'ring."
    elif low.startswith("/post"):
        try:
            when, body = posts.parse(text)
            p = posts.add(state, when, body, m.get("photo"))
            entry["reply"] = (f"Post {p['id']} navbatga qo'yildi: {posts.local(p['at'])} (Toshkent)"
                              + (" + rasm" if p.get("photo") else "") + f"\n\n{body[:300]}")
        except ValueError as e:
            entry["reply"] = str(e)
        entry["category"] = "post"
    elif low.startswith("/start") or low.startswith("/yordam"):
        entry["reply"] = ("Buyruqlar:\n/vazifa <ish> — Claude agentiga topshiriq\n/qoida <matn> — miyaga yangi qoida\n"
                          "/holat — tizim holati\n/xulosa — oxirgi 24 soat xulosasi\n"
                          "/post <sana vaqt> <matn> — kanalga rejalashtirilgan post (/postlar, /postochir)\n"
                          "/ofis — video ofisi bugun nima qilyapti (/ofisochir <id> — videoni joylamaslik)\n"
                          "Oddiy yozsangiz ham bo'ladi: o'zim ish yoki savolligini ajrataman.")
    else:
        d = brain.owner_decide(text)
        if d.get("task"):
            entry["reply"] = dispatch_task(d.get("task_text") or text, m["ref"]["chat_id"])
            entry["category"] = "vazifa"
        else:
            entry["reply"] = str(d.get("reply") or "Tushundim.")[:3500]
    tg.reply(m, entry["reply"])
    return entry


def office_status(state: dict) -> str:
    """Video ofisining bugungi rejasi va har bir videoning holati."""
    plan_f = ROOT / "office" / "plan.json"
    lines = []
    if plan_f.exists():
        plan = json.loads(plan_f.read_text(encoding="utf-8"))
        lines.append(f"👔 Boshliq rejasi ({plan.get('date', '?')}): {plan.get('note', '')}")
        for j in plan.get("jobs", []):
            ready = (ROOT / "office" / "ready" / f"{j['id']}.json").exists()
            st = state.get("videos", {}).get(j["id"], {})
            done = [p for p, v in st.items() if isinstance(v, dict) and v.get("done")]
            stage = ("📤 joylandi: " + ", ".join(done)) if done else ("🎬 tayyor, navbatda" if ready else "✍️ ishlanmoqda")
            if st.get("cancelled"):
                stage = "⛔ bekor qilingan"
            lines.append(f"• {j['id']} — {j.get('idea', '')[:70]} → {stage} ({j.get('publish_at', '')} Toshkent)")
    else:
        lines.append("Ofis hali birinchi rejani tuzmagan (har kuni 06:41 da ishlaydi).")
    return "\n".join(lines)


def collect(sources: list, state: dict, problems: list) -> list[dict]:
    msgs = []
    for name, src in sources:
        try:
            got = src.collect(state)
            log.info("%s: %d ta yangi xabar", name, len(got))
            msgs += [(src, m) for m in got]
        except Exception as e:  # noqa: BLE001
            log.error("%s: %s", name, e)
            problems.append(f"{name}: {e}"[:300])
    return msgs


def run() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = load_config()
    lim = cfg["limits"]
    state = store.load_state()
    problems: list[str] = []

    tg = Telegram(cfg["telegram"])
    sources = [("telegram", tg)] if tg.enabled else []
    for acc in cfg["youtube"]:
        yt = YouTube(acc)
        if yt.enabled:
            sources.append((f"youtube/{acc['name']}", yt))
    for acc in cfg["instagram"]:
        ig = Instagram(acc, lim["media_to_scan"])
        if ig.enabled:
            sources.append((f"instagram/{acc['name']}", ig))
    if not sources:
        log.error("Hech bir manbaning kaliti yo'q (README: Secrets).")
        return 1

    collected = collect(sources, state, problems)
    src_by = {name.split("/")[0] + "/" + getattr(src, "acc", getattr(src, "cfg", {})).get("name", ""): src
              for name, src in sources}
    keys = {m["key"] for _, m in collected}
    for m in state.pop("pending", []):  # oldin modellar ishlamagani uchun qolib ketgan Telegram xabarlari
        src = src_by.get(f"telegram/{m['account']}")
        if src and m["key"] not in keys:
            collected.append((src, m))
    pairs = [(s, m) for s, m in collected if not store.seen(state, m["key"])]
    log_entries = []

    for src, m in [(s, m) for s, m in pairs if m.get("is_owner")]:
        try:
            res = handle_owner(tg, m, state)
        except Exception as e:  # noqa: BLE001
            res = {"category": "egasi", "reply": "", "notify": False, "note": f"xato: {e}"[:200], "blocked": ""}
            problems.append(f"egasi buyrug'i: {e}"[:300])
            try:
                tg.reply(m, "Hozir javob bera olmadim (modellar band). Birozdan keyin qayta yozing.")
            except Exception:  # noqa: BLE001
                pass
        store.mark_seen(state, m["key"])
        log_entries.append(_log(m, res, sent=bool(res["reply"])))

    others = []
    for s, m in pairs:
        if m.get("is_owner"):
            continue
        if not m.get("addressed", True):
            store.mark_seen(state, m["key"])  # begona guruh suhbati: o'qilmaydi, saqlanmaydi
            continue
        # Ism va viktorina postlari: bu izohlarga inbox.fast (modelsiz) javob beradi — bu yerda o'tkaziladi.
        # Kesishdan OLDIN ajratiladi: aks holda 30 talik navbatni minglab ism izohlari egallab, boshqa postlar
        # izohlari modelga hech qachon yetmasdi (2026-12-16)
        if (m.get("ref") or {}).get("kind") == "comment" and (
                hangul.fast_reply(m.get("context", ""), m["text"]) or tarjima.is_post(m.get("context", ""))):
            store.mark_seen(state, m["key"])
            continue
        others.append((s, m))
    # Qayta jonlantirish navbati minglab bo'lishi mumkin: modelga faqat shu ishda yuboriladiganlari beriladi
    others.sort(key=lambda sm: bool(sm[1].get("reengage")))
    others = others[:lim["max_replies_per_run"] + lim["batch_size"]]
    day_ago = store.now() - timedelta(days=1)
    day_log = [e for e in store.read_log(day_ago) if e.get("sent")]
    per_author = Counter(_who(e) for e in day_log)
    # Faqat ochiq izohlarga javoblar: shaxsiy yozishma boshqa odamlar so'roviga qo'shilmaydi
    recent = [e["reply"] for e in day_log if e.get("reply") and e.get("private") is False]
    sent_total, to_notify = 0, []

    for i in range(0, len(others), lim["batch_size"]):
        batch = others[i:i + lim["batch_size"]]
        try:
            decisions = brain.decide([m for _, m in batch], recent)
        except Exception as e:  # noqa: BLE001
            problems.append(f"modellar javob bermadi: {e}"[:300])
            # YouTube/Instagram xabarlari keyingi safar qayta o'qiladi; Telegram'nikini saqlab qo'yamiz
            pend = state.setdefault("pending", [])
            pend += [m for _, m in batch if m["source"] == "telegram"]
            state["pending"] = pend[-200:]
            continue
        for src, m in batch:
            if m["key"] not in decisions:
                if m["source"] == "telegram":
                    state.setdefault("pending", []).append(m)
                continue  # model bu xabarga qaror chiqarmadi: seen qilinmaydi, keyingi safar qayta boradi
            res = brain.guard(m, decisions[m["key"]])
            sent = False
            if res["reply"]:
                if sent_total >= lim["max_replies_per_run"]:
                    if m["source"] == "telegram":
                        state.setdefault("pending", []).append(m)
                    continue  # seen qilinmaydi: keyingi ishga tushishda javob oladi
                elif per_author[_who(m)] >= lim["max_replies_per_author_per_day"]:
                    res["blocked"] = "bu odamga bugungi javob limiti"
                else:
                    try:
                        src.reply(m, res["reply"])
                        sent = True
                        sent_total += 1
                        if not m.get("private"):
                            recent.append(res["reply"])
                        per_author[_who(m)] += 1
                    except Exception as e:  # noqa: BLE001
                        res["blocked"] = f"yuborilmadi: {e}"[:200]
                        problems.append(f"{m['source']}/{m['account']} javob: {e}"[:300])
            if res["notify"]:
                to_notify.append((m, res))
            store.mark_seen(state, m["key"])
            log_entries.append(_log(m, res, sent))

    post_notes = posts.send_due(state, posts.Channel(cfg.get("posts", {})))
    try:
        post_notes += publish.publish_due(state)  # 3-menejer: ofis videolari
        publish.collect_stats(state)
    except Exception as e:  # noqa: BLE001
        problems.append(f"nashr: {e}"[:300])
    for n in post_notes:
        log.info("post: %s", n.split(":")[0])  # faqat holat, matnsiz (public log)
    if post_notes and tg.enabled:
        _safe_notify(tg, "\n".join(post_notes))

    if to_notify and tg.enabled:
        lines = ["Ko'rib chiqing:"]
        for m, res in to_notify[:20]:
            lines.append(f"\n• [{m['source']}/{m['account']}] {m['author']}: {m['text'][:300]}\n  → {res['note'] or res['category']}"
                         + (f" (javob berildi: {res['reply'][:150]})" if res["reply"] and not res["blocked"] else ""))
        _safe_notify(tg, "\n".join(lines))

    new_problems = sorted(set(problems))
    if new_problems and new_problems != state.get("last_problems") and tg.enabled:
        _safe_notify(tg, "Inbox agentida muammo:\n" + "\n".join(f"• {p}" for p in new_problems))
    state["last_problems"] = new_problems
    state["last_run"] = store.iso()

    store.append_log(log_entries)
    store.prune_log(lim["log_keep_days"])
    store.prune_seen(state, lim["log_keep_days"])
    store.save_state(state)
    owner_n = sum(1 for _, m in pairs if m.get("is_owner"))
    log.info("Tayyor: %d xabar (egasidan %d), begonalarga %d javob, %d tasi egasiga yuborildi",
             len(pairs), owner_n, sent_total, len(to_notify))
    return 0


def _log(m: dict, res: dict, sent: bool) -> dict:
    return {"ts": store.iso(), "source": m["source"], "account": m["account"], "author": m["author"],
            "author_id": m["author_id"], "text": m["text"][:500], "category": res["category"],
            "reply": res["reply"], "sent": sent, "notify": res["notify"], "note": res["note"],
            "blocked": res["blocked"], "private": bool(m.get("private"))}


def _who(e: dict) -> str:
    return f"{e.get('source', '')}:{e.get('author_id') or e.get('author', '')}"


def _safe_notify(tg: Telegram, text: str) -> None:
    try:
        tg.notify_owner(text)
    except Exception as e:  # noqa: BLE001
        log.error("Egasiga xabar yuborilmadi: %s", e)


if __name__ == "__main__":
    sys.exit(run())
