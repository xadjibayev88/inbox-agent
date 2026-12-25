"""Video-bot: egasi videoni tashlaydi, agentlar guruhi (.github/workflows/ugc.yml) undan hook-Reels yasaydi va shu yerga qaytaradi.

  python -m ugc.bot listen --minutes 345   # izoh-tez.yml ichida fonda turadi (Telegram long-poll)
  python -m ugc.bot fetch                  # ugc.yml: topshiriqni ochadi ($UGC_JOB), videoni work/ugc/in/ ga yuklaydi
  python -m ugc.bot status "matn"          # chatdagi bitta holat xabarini yangilaydi
  python -m ugc.bot reel                   # qaysi reel tuzatilyapti (bo'sh — hammasi)
  python -m ugc.bot send | save | fail     # natija, holatni shifrlab saqlash, xato xabari

Repo va loglar ochiq: topshiriq (chat, fayl id, izoh) faqat BRAIN_KEY bilan shifrlangan holda uzatiladi, logga matn yozilmaydi.
Bot API faylni 20 MB gacha beradi; TG_API_ID/TG_API_HASH (my.telegram.org) bo'lsa Telethon orqali 2 GB gacha.
"""
from __future__ import annotations

import asyncio
import html
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

import requests

from inbox.store import _fernet

ROOT = Path(__file__).resolve().parent.parent
WORK = Path(os.environ.get("UGC_WORK") or ROOT / "work" / "ugc")
JOBS = ROOT / "ugc" / "jobs"
LIMIT = 20 * 1024 * 1024
ID = re.compile(r"#(u\d{4}[a-z0-9]{3})\b")
env = lambda k: os.environ.get(k, "").strip()            # noqa: E731

HELP = """🎬 <b>Menga videoni tashlang</b> — agentlar guruhi undan tayyor Reels'lar yasab, shu yerga qaytaradi:

• ilmoq (hook), kesilgan lavhalar, titrlar, ovoz effektlari
• muqova (fon) rasmi
• nusxalashga tayyor tavsif va heshteglar

creata.gg va goprep.gg qoidalari har reelda tekshiriladi.

<b>Ko'rsatma berish:</b> videoning izohiga yozing. Masalan: «2 ta reel, kulgili bo'lsin».
<b>Tuzatish:</b> tayyor reelga «javob» (reply) qilib yozing. Masalan: «ilmoqni o'zgartir».
<b>Bir nechta bo'lak:</b> hammasini bitta albom qilib yuboring."""

BIG = """⚠️ Bu video {mb} MB. Telegram botlarga oddiy yo'l bilan faqat 20 MB gacha fayl beradi.

Hozircha ikki yo'l bor:
1. Videoni 20 MB dan kichik bo'laklarga bo'lib, bitta albom qilib yuboring.
2. Yuborishda sifatni 480p yoki 720p ga tushiring.

Cheklovni butunlay olib tashlash uchun GitHub'da <code>TG_API_ID</code> va <code>TG_API_HASH</code> sirlarini qo'shing (my.telegram.org)."""

AFTER = """✅ <b>Hammasi tayyor.</b> creata.gg uchun:

1. Reelni joylang, muqovani tanlang, tavsifni nusxalab qo'ying.
2. «Paid partnership» (reklama) belgisini yoqing.
3. Joylagach, o'zingiz izohda <code>goprep.gg</code> deb yozib qo'ying.
4. Havolani <b>3 soat ichida</b> creata.gg ga yuboring.

Biror reel yoqmasa, o'sha videoga javob qilib nimani o'zgartirishni yozing.
Kod: #{id}"""


def api(method: str, files: dict | None = None, **p):
    tok = env("UGC_BOT_TOKEN")
    p = {k: json.dumps(v) if files and isinstance(v, (dict, list)) else v for k, v in p.items() if v is not None}
    for i in range(4):
        try:
            r = requests.post(f"https://api.telegram.org/bot{tok}/{method}", timeout=300 if files else 70,
                              **({"data": p, "files": {k: (Path(f).name, Path(f).read_bytes()) for k, f in files.items()}} if files else {"json": p}))
            d = r.json()
        except (requests.RequestException, ValueError) as e:
            if i == 3:
                raise RuntimeError(f"Telegram {method}: {type(e).__name__}") from None    # xato matnida token bo'lgan havola bor
            time.sleep(3 * (i + 1))
            continue
        if d.get("ok"):
            return d["result"]
        wait = (d.get("parameters") or {}).get("retry_after")
        if wait and i < 3:
            time.sleep(min(60, wait + 1))
            continue
        raise RuntimeError(f"Telegram {method}: {d.get('description')}")


def say(chat, text: str, reply: int | None = None) -> int:
    return api("sendMessage", chat_id=chat, text=text, parse_mode="HTML", link_preview_options={"is_disabled": True},
               reply_parameters={"message_id": reply, "allow_sending_without_reply": True} if reply else None)["message_id"]


def seal(d: dict) -> str:
    return _fernet().encrypt(json.dumps(d, ensure_ascii=False).encode()).decode()


def unseal(s: str) -> dict:
    return json.loads(_fernet().decrypt(s.strip().encode()))


# ——— tinglovchi
def media(m: dict) -> dict | None:
    v = m.get("video") or m.get("video_note") or m.get("animation")
    d = m.get("document") or {}
    if not v and (d.get("mime_type") or "").startswith("video/"):
        v = d
    return v and {"file": v["file_id"], "size": v.get("file_size") or 0, "msg": m["message_id"]}


def dispatch(job: dict) -> None:
    r = requests.post(f"https://api.github.com/repos/{env('GITHUB_REPOSITORY')}/actions/workflows/ugc.yml/dispatches", timeout=30,
                      headers={"Authorization": f"Bearer {env('GH_TOKEN')}", "Accept": "application/vnd.github+json"},
                      json={"ref": env("GITHUB_REF_NAME"), "inputs": {"job": seal(job)}})
    if r.status_code != 204:
        raise RuntimeError(f"GitHub ishni boshlamadi ({r.status_code})")


def new_id() -> str:
    return f"u{time.strftime('%m%d')}{''.join(random.choices('abcdefghjkmnpqrstuvwxyz23456789', k=3))}"


def accept(ms: list[dict], go=dispatch) -> None:
    """Bitta video yoki albom → bitta ish."""
    chat, first = ms[0]["chat"]["id"], ms[0]["message_id"]
    vids = [media(m) for m in ms]
    big = max(v["size"] for v in vids)
    if big > LIMIT and not (env("TG_API_ID") and env("TG_API_HASH")):
        say(chat, BIG.format(mb=round(big / 1048576)), first)
        return
    note = "\n".join(m["caption"] for m in ms if m.get("caption"))[:1500]
    j = {"id": new_id(), "mode": "new", "chat": chat, "vids": vids, "note": note, "reply": first}
    j["status"] = say(chat, "📥 Video keldi, agentlar ishga tushyapti…", first)
    go(j)


def text(m: dict, go=dispatch) -> None:
    chat, t = m["chat"]["id"], (m.get("text") or "").strip()
    r = m.get("reply_to_message") or {}
    src = (r.get("caption") or r.get("text") or "")
    k = ID.search(src) or ID.search(t)
    if t.startswith("/") or not t or not k:
        say(chat, HELP if t.startswith("/") or not r else "Qaysi reelni tuzatay? Kodli (#u…) videoga javob qilib yozing.", None if t.startswith("/") else m["message_id"])
        return
    n = re.search(r"🎬 (\d+)/\d+", src)
    j = {"id": k[1], "mode": "edit", "chat": chat, "note": t[:1500], "reel": int(n[1]) if n else None, "reply": m["message_id"]}
    j["status"] = say(chat, "✏️ Tushundim, tuzatyapman…", m["message_id"])
    go(j)


def listen(minutes: float) -> None:
    owner = env("TELEGRAM_OWNER_ID")
    if not env("UGC_BOT_TOKEN") or not owner:
        print("UGC_BOT_TOKEN yo'q — video-bot o'chiq")
        return
    api("setMyCommands", commands=[{"command": "start", "description": "Bot qanday ishlaydi"}])
    end, off, album = time.time() + minutes * 60, 0, {}
    print("video-bot tinglayapti")
    while time.time() < end or album:
        try:
            ups = api("getUpdates", offset=off, timeout=2 if album else 50, allowed_updates=["message"])
        except RuntimeError as e:
            print("kutish:", e)
            time.sleep(15)
            continue
        for u in ups:
            off = u["update_id"] + 1
            m = u.get("message") or {}
            if str((m.get("from") or {}).get("id")) != owner or m["chat"].get("type") != "private":
                continue
            try:
                if not media(m):
                    text(m)
                elif m.get("media_group_id"):
                    album.setdefault(m["media_group_id"], []).append(m)
                else:
                    accept([m])
            except Exception as e:                                   # bitta xabar xatosi botni to'xtatmasin
                print("xabar xatosi:", type(e).__name__)
                say(m["chat"]["id"], "⚠️ Ishni boshlab bo'lmadi. Bir daqiqadan keyin qayta yuboring.", m["message_id"])
        if not ups:                                                  # albomning hamma bo'lagi keldi (2 s jimlik)
            for ms in album.values():
                try:
                    accept(sorted(ms, key=lambda m: m["message_id"]))
                except Exception as e:
                    print("albom xatosi:", type(e).__name__)
                    say(ms[0]["chat"]["id"], "⚠️ Ishni boshlab bo'lmadi. Bir daqiqadan keyin qayta yuboring.")
            album = {}
    api("getUpdates", offset=off, timeout=0, limit=1)                # o'qilganlarni tasdiqlash


# ——— ish ichida (ugc.yml)
job = lambda: json.loads((WORK / "job.json").read_text(encoding="utf-8"))      # noqa: E731


def status(t: str) -> None:
    if not (WORK / "job.json").exists():                              # sinov klipi
        return
    j = job()
    try:
        api("editMessageText", chat_id=j["chat"], message_id=j["status"], text=t)
    except RuntimeError as e:
        print(e)                                                      # holat xabari muhim emas


async def telethon(vids: list[dict], out: Path) -> None:
    from telethon import TelegramClient, functions, types
    from telethon.sessions import StringSession
    c = TelegramClient(StringSession(), int(env("TG_API_ID")), env("TG_API_HASH"))
    await c.start(bot_token=env("UGC_BOT_TOKEN"))
    try:
        r = await c(functions.messages.GetMessagesRequest(id=[types.InputMessageID(v["msg"]) for v in vids]))
        for i, m in enumerate(r.messages):
            await c.download_media(m, file=str(out / f"{i}.mp4"))
    finally:
        await c.disconnect()


def fetch() -> None:
    j = unseal(env("UGC_JOB"))
    WORK.mkdir(parents=True, exist_ok=True)
    if j["mode"] == "edit":
        f = JOBS / f"{j['id']}.enc"
        if not f.exists():
            (WORK / "job.json").write_text(json.dumps(j), encoding="utf-8")
            raise SystemExit("bu ish topilmadi")
        old = unseal(f.read_text())
        j["vids"], j["notes"] = old["vids"], old.get("notes", [])
        for k in ("plan", "transcript"):
            (WORK / f"{k}.json").write_text(json.dumps(old[k], ensure_ascii=False, indent=1), encoding="utf-8")
    (WORK / "job.json").write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
    (WORK / "topshiriq.md").write_text(
        (f"TUZATISH. Reel: {j.get('reel') or 'barchasi'}. Eski reja: plan.json.\n" if j["mode"] == "edit" else "YANGI VIDEO.\n")
        + (f"Egasining gapi: {j['note']}\n" if j["note"] else "Egasi qo'shimcha ko'rsatma bermagan.\n"), encoding="utf-8")
    out = WORK / "in"
    out.mkdir(exist_ok=True)
    if max(v["size"] for v in j["vids"]) > LIMIT:
        asyncio.run(telethon(j["vids"], out))
    else:
        for i, v in enumerate(j["vids"]):
            p = api("getFile", file_id=v["file"])["file_path"]
            try:
                r = requests.get(f"https://api.telegram.org/file/bot{env('UGC_BOT_TOKEN')}/{p}", timeout=300)
                r.raise_for_status()
            except requests.RequestException as e:
                raise SystemExit(f"yuklab olinmadi: {type(e).__name__}") from None
            (out / f"{i}.mp4").write_bytes(r.content)
    print(f"{len(j['vids'])} ta video yuklandi")


def plan() -> dict:
    return json.loads((WORK / "plan.json").read_text(encoding="utf-8"))


def send() -> None:
    j, P = job(), plan()["reels"]
    qc = json.loads((WORK / "out" / "qc.json").read_text())
    want = [k for k in qc if j["mode"] == "new" or not j.get("reel") or k.split("-")[0] == str(j["reel"])]
    for k in want:
        n = int(k.split("-")[0])
        r, v, cov = P[n - 1], WORK / "out" / f"{k}.mp4", WORK / "out" / f"{k}-muqova.jpg"
        th = WORK / "out" / f"{k}-th.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cov, "-vf", "scale=180:320", "-q:v", "4", th], check=True)
        hook = html.escape(" ".join(r["hook"]).replace("*", ""))
        api("sendVideo", {"video": v, "thumbnail": th}, chat_id=j["chat"], width=1080, height=1920, duration=round(qc[k]["sec"]),
            supports_streaming=True, parse_mode="HTML", caption=f"🎬 {n}/{len(P)} · <b>{hook}</b>\n{html.escape(r.get('why', ''))[:500]}\n⏱ {qc[k]['sec']:.0f} s · #{j['id']}")
        api("sendDocument", {"document": cov}, chat_id=j["chat"], caption=f"🖼 {n}-reel muqovasi (fon)")
        say(j["chat"], f"📝 {n}-reel tavsifi (bosib nusxalang):\n<pre>{html.escape(r['caption'])}</pre>")
    if (n := P and plan().get("izoh")):
        say(j["chat"], "💬 " + html.escape(str(n))[:1500])
    say(j["chat"], AFTER.format(id=j["id"]))


def save() -> None:
    j = job()
    JOBS.mkdir(exist_ok=True)
    (JOBS / f"{j['id']}.enc").write_text(seal({"vids": j["vids"], "notes": (j.get("notes", []) + [j["note"]])[-10:], "plan": plan(),
                                               "transcript": json.loads((WORK / "transcript.json").read_text(encoding="utf-8"))}))


def fail() -> None:
    f = WORK / "xato.txt"
    why = f.read_text(encoding="utf-8").strip()[:600] if f.exists() else ""
    if (WORK / "job.json").exists():
        j = job()
    else:
        j = unseal(env("UGC_JOB"))
    say(j["chat"], "⚠️ Bu safar tayyorlab bo'lmadi." + (f"\nSabab: {html.escape(why)}" if why else "") + "\nVideoni qayta yuborib ko'ring; yana shunday bo'lsa, menga (Claude) ayting.", j.get("reply"))


def check() -> None:
    """Sirlar va 20 MB dan katta fayl yo'li ishlashini tekshiradi: egasiga ovozsiz sinov fayli, Telethon bilan qayta yuklash, o'chirish."""
    print("bot:", "@" + api("getMe")["username"])
    print("sirlar:", {k: bool(env(k)) for k in ("TELEGRAM_OWNER_ID", "BRAIN_KEY", "TG_API_ID", "TG_API_HASH")})
    data, out = os.urandom(24 << 20), WORK / "tekshir"
    out.mkdir(parents=True, exist_ok=True)
    (f := out / "sinov.bin").write_bytes(data)
    m = api("sendDocument", {"document": f}, chat_id=env("TELEGRAM_OWNER_ID"), disable_notification=True, caption="Tekshiruv, hozir o'chadi")
    try:
        asyncio.run(telethon([{"msg": m["message_id"]}], out))
    except Exception as e:
        raise SystemExit(f"katta fayl: XATO {type(e).__name__}") from None      # xato matnida sir bo'lishi mumkin
    finally:
        api("deleteMessage", chat_id=m["chat"]["id"], message_id=m["message_id"])
    if not (out / "0.mp4").exists() or (out / "0.mp4").read_bytes() != data:
        raise SystemExit("katta fayl: XATO, yuklangan fayl asliga teng emas")
    print("katta fayl: joyida, 24 MB to'liq yuklandi")


def main() -> None:
    a = sys.argv[1:]
    if a[0] == "listen":
        listen(float(a[2]) if a[1:2] == ["--minutes"] else 345)
    elif a[0] == "status":
        status(a[1])
    elif a[0] == "reel":                                              # tuzatishda faqat aytilgan reel render qilinadi
        print((job().get("reel") if (WORK / "job.json").exists() else None) or "")
    else:
        {"fetch": fetch, "send": send, "save": save, "fail": fail, "check": check}[a[0]]()


if __name__ == "__main__":
    main()
