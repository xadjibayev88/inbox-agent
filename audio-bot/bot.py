"""@audio_ajrat_bot — videodan musiqani (ovozni) MP3 qilib ajratadi. Faqat standart kutubxona va ffmpeg.

Webhook rejimi: xabar kelganda server uyg'onadi, bo'sh turganda uxlaydi. Fayllar ish tugashi bilan o'chadi, hech narsa saqlanmaydi.
Muhit: TELEGRAM_BOT_TOKEN (majburiy), PORT, RENDER_EXTERNAL_HOSTNAME yoki RAILWAY_PUBLIC_DOMAIN (webhook manzili, serverning o'zi beradi).
"""
import hashlib
import hmac
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
import uuid
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
ASOS = os.environ.get("TELEGRAM_API", "https://api.telegram.org")
SIR = hashlib.sha256(f"webhook:{TOKEN}".encode()).hexdigest()[:48]
ENG_KATTA = 20 * 1024 * 1024      # Telegram botga bundan katta faylni yuklab olishga bermaydi
TANA_CHEGARA = 1024 * 1024
ISHCHI = threading.Semaphore(2)   # kichik server: bir vaqtda ikkita video
KORILGAN = deque(maxlen=500)
QULF = threading.Lock()

SALOM = ("Salom! Menga video yuboring, undagi musiqani MP3 qilib qaytaraman.\n\n"
         "• Oddiy video, dumaloq video yoki video fayl bo'ladi\n• Hajmi 20 MB gacha\n\nVideoni shu yerga tashlang.")
KATTA = "Bu video 20 MB dan katta, Telegram bunday faylni botga bermaydi.\n\nVideoni qisqartirib yoki sifatini pasaytirib qayta yuboring."


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def api(usul, fayl=None, **maydon):
    """Telegram API. fayl: (maydon nomi, yo'l, ko'rinadigan nom)."""
    url = f"{ASOS}/bot{TOKEN}/{usul}"
    if fayl:
        ch = uuid.uuid4().hex
        tana = b"".join(f'--{ch}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in maydon.items())
        tana += f'--{ch}\r\nContent-Disposition: form-data; name="{fayl[0]}"; filename="{fayl[2]}"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()
        tana += Path(fayl[1]).read_bytes() + f"\r\n--{ch}--\r\n".encode()
        r = urllib.request.Request(url, tana, {"Content-Type": f"multipart/form-data; boundary={ch}"})
    else:
        r = urllib.request.Request(url, json.dumps(maydon).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=120) as j:
            return json.load(j)["result"]
    except urllib.error.HTTPError as e:   # manzilda token bor: xatoga manzil qo'shilmaydi
        raise RuntimeError(f"{usul}: {e.code} {e.read()[:200].decode(errors='replace')}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"{usul}: {type(e.reason).__name__}") from None


def media(x):
    """Xabardagi video yoki ovoz: (file_id, hajm, nom) yoki None."""
    for k in ("video", "video_note", "animation", "document", "audio", "voice"):
        m = x.get(k)
        if m and (k != "document" or str(m.get("mime_type", "")).startswith(("video/", "audio/"))):
            return m["file_id"], m.get("file_size") or 0, Path(m.get("file_name") or "").stem
    return None


def toza_nom(s):
    return re.sub(r"\s+", " ", re.sub(r'[\\/:*?"<>|\r\n\x00-\x1f]+', " ", s or "")).strip()[:60]


def ovoz_bormi(yol):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(yol)], capture_output=True, text=True, timeout=60)
    return bool(r.stdout.strip())


def mp3(kirish, chiqish):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(kirish), "-map", "0:a:0", "-vn", "-map_metadata", "-1", "-c:a", "libmp3lame", "-q:a", "2", "-ar", "44100", str(chiqish)],
                       capture_output=True, text=True, timeout=300)
    if r.returncode:
        raise RuntimeError("ffmpeg: " + r.stderr.strip()[-200:])


def ajrat(chat, xabar, file_id, nom):
    with ISHCHI, tempfile.TemporaryDirectory() as d:
        api("sendChatAction", chat_id=chat, action="upload_voice")
        f = api("getFile", file_id=file_id)
        kirish, chiqish = Path(d) / "kirish", Path(d) / "musiqa.mp3"
        try:
            with urllib.request.urlopen(f"{ASOS}/file/bot{TOKEN}/{f['file_path']}", timeout=180) as j, open(kirish, "wb") as fh:
                while b := j.read(1 << 18):
                    fh.write(b)
        except urllib.error.URLError as e:
            raise RuntimeError(f"yuklab olish: {type(e).__name__}") from None
        if not ovoz_bormi(kirish):
            return api("sendMessage", chat_id=chat, text="Bu videoda ovoz yo'q ekan. Boshqasini yuboring.", reply_parameters={"message_id": xabar, "allow_sending_without_reply": True})
        mp3(kirish, chiqish)
        nom = toza_nom(nom) or "Musiqa"
        return api("sendAudio", ("audio", chiqish, "musiqa.mp3"), chat_id=chat, title=nom, performer="@audio_ajrat_bot",
                   reply_parameters=json.dumps({"message_id": xabar, "allow_sending_without_reply": True}))


def ishla(u):
    x = u.get("message")
    if not x:
        return
    chat, m = x["chat"]["id"], media(x)
    try:
        if not m:
            if x["chat"]["type"] == "private":   # guruhda oddiy gaplarga javob bermaydi
                api("sendMessage", chat_id=chat, text=SALOM if str(x.get("text", "")).startswith("/") else "Menga video yuboring, musiqasini MP3 qilib beraman.")
            return
        if m[1] > ENG_KATTA:
            api("sendMessage", chat_id=chat, text=KATTA)
            return
        t = time.time()
        ajrat(chat, x["message_id"], m[0], m[2] or x.get("caption", ""))
        log(f"tayyor: {m[1] / 1e6:.1f} MB, {time.time() - t:.1f} s")
    except Exception as e:  # noqa: BLE001 — odam javobsiz qolmasin
        log("xato:", type(e).__name__, str(e)[:200])
        try:
            api("sendMessage", chat_id=chat, text=KATTA if "file is too big" in str(e) else "Bu videoni ocholmadim. Yana bir marta yuboring yoki boshqa formatda sinab ko'ring.")
        except RuntimeError as e2:
            log("javob ham ketmadi:", e2)


class Server(BaseHTTPRequestHandler):
    def _javob(self, kod, matn=b"ok"):
        self.send_response(kod)
        self.send_header("Content-Length", str(len(matn)))
        self.end_headers()
        self.wfile.write(matn)

    def do_GET(self):
        self._javob(200 if self.path in ("/", "/health") else 404)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        if self.path != "/telegram" or not hmac.compare_digest(self.headers.get("X-Telegram-Bot-Api-Secret-Token", ""), SIR):
            return self._javob(403, b"")
        if n > TANA_CHEGARA:
            return self._javob(413, b"")
        try:
            u = json.loads(self.rfile.read(n))
            nom = u["update_id"]
        except (ValueError, KeyError, TypeError):
            return self._javob(400, b"")
        with QULF:   # Telegram javob kechiksa xabarni qayta yuboradi
            yangi = nom not in KORILGAN
            KORILGAN.append(nom)
        self._javob(200)
        if yangi:
            threading.Thread(target=ishla, args=(u,), daemon=True).start()

    def log_message(self, *a):
        pass


def sozla():
    """Webhook, buyruqlar va bot tavsifi."""
    domen = os.environ.get("RENDER_EXTERNAL_HOSTNAME") or os.environ.get("RAILWAY_PUBLIC_DOMAIN")
    if not domen:
        log("server manzili noma'lum: webhook qo'yilmadi")
        return
    url = f"https://{domen}/telegram"
    try:
        if api("getWebhookInfo").get("url") != url:
            api("setMyCommands", commands=[{"command": "start", "description": "Boshlash"}])
            api("setMyDescription", description="Video yuboring, undagi musiqani MP3 qilib qaytaraman.")
            api("setMyShortDescription", short_description="Videodan musiqa ajratadi (MP3)")
        api("setWebhook", url=url, secret_token=SIR, allowed_updates=["message"], max_connections=10)
        log("webhook tayyor")
    except RuntimeError as e:
        log("sozlash xatosi:", e)


if __name__ == "__main__":
    if not TOKEN:
        sys.exit("TELEGRAM_BOT_TOKEN yo'q")
    srv = ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8080"))), Server)
    threading.Thread(target=sozla, daemon=True).start()
    log("ishga tushdi")
    srv.serve_forever()
