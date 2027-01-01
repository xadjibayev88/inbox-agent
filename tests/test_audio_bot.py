"""@audio_ajrat_bot: soxta Telegram bilan to'liq yo'l (video → mp3), ovozsiz video, katta fayl, begona so'rov."""
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg yo'q")
class AudioBot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = tempfile.TemporaryDirectory()
        d = Path(cls.d.name)
        for nom, ovoz in (("bor", True), ("yoq", False)):
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc=s=160x120:d=2", *(["-f", "lavfi", "-i", "sine=d=2"] if ovoz else []), "-shortest", str(d / f"{nom}.mp4")], check=True)
        cls.kelgan = kelgan = []

        class Soxta(BaseHTTPRequestHandler):
            def _j(self, tana, tur="application/json"):
                self.send_response(200); self.send_header("Content-Type", tur); self.send_header("Content-Length", str(len(tana))); self.end_headers(); self.wfile.write(tana)

            def do_GET(self):
                self._j((d / self.path.rsplit("/", 1)[1]).read_bytes(), "video/mp4")

            def do_POST(self):
                tana = self.rfile.read(int(self.headers["Content-Length"])); usul = self.path.rsplit("/", 1)[1]
                kelgan.append((usul, tana))
                self._j(json.dumps({"ok": True, "result": {"file_path": json.loads(tana)["file_id"] + ".mp4"} if usul == "getFile" else {}}).encode())

            def log_message(self, *a):
                pass
        cls.tg = ThreadingHTTPServer(("127.0.0.1", 0), Soxta); threading.Thread(target=cls.tg.serve_forever, daemon=True).start()
        os.environ.update(TELEGRAM_BOT_TOKEN="1:sinov", TELEGRAM_API=f"http://127.0.0.1:{cls.tg.server_port}")
        s = importlib.util.spec_from_file_location("audio_bot", ROOT / "audio-bot" / "bot.py"); cls.bot = importlib.util.module_from_spec(s); s.loader.exec_module(cls.bot)
        cls.bot.log = lambda *a: None
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), cls.bot.Server); threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.n = 0

    @classmethod
    def tearDownClass(cls):
        for s in (cls.srv, cls.tg):
            s.shutdown(); s.server_close()
        cls.d.cleanup()

    def yubor(self, xabar, sir=None, n=None):
        type(self).n += 1
        u = {"update_id": n or self.n, "message": {"message_id": 5, "chat": {"id": 9, "type": "private"}, **xabar}}
        r = urllib.request.Request(f"http://127.0.0.1:{self.srv.server_port}/telegram", json.dumps(u).encode(), {"X-Telegram-Bot-Api-Secret-Token": self.bot.SIR if sir is None else sir})
        with urllib.request.urlopen(r, timeout=10) as j:
            return j.status

    def kut(self, usul):
        for _ in range(100):
            for k, t in list(self.kelgan):
                if k == usul:
                    self.kelgan.clear()
                    return t
            time.sleep(0.1)
        self.fail(f"{usul} kelmadi: {[k for k, _ in self.kelgan]}")

    def test_video_mp3(self):
        self.yubor({"video": {"file_id": "bor", "file_size": 9000, "file_name": 'Sevgi "qo\'shig\'i".mp4'}})
        t = self.kut("sendAudio")
        self.assertIn(b"audio/mpeg", t)
        self.assertIn("Sevgi".encode(), t)
        self.assertGreater(len(t), 5000)

    def test_ovozsiz(self):
        self.yubor({"video": {"file_id": "yoq", "file_size": 9000}})
        self.assertIn("ovoz yo'q", json.loads(self.kut("sendMessage"))["text"])

    def test_katta(self):
        self.yubor({"document": {"file_id": "bor", "file_size": 30_000_000, "mime_type": "video/mp4"}})
        self.assertIn("20 MB", json.loads(self.kut("sendMessage"))["text"])

    def test_start(self):
        self.yubor({"text": "/start"})
        self.assertIn("Salom", json.loads(self.kut("sendMessage"))["text"])

    def test_havola(self):
        asl, d = self.bot.havoladan, Path(self.d.name)
        try:
            self.bot.havoladan = lambda url, papka: (d / "bor.mp4", "kimdir")
            self.yubor({"text": "mana https://www.instagram.com/reel/AbC_12-x/?igsh=1"})
            self.assertIn("Instagram · kimdir".encode(), self.kut("sendAudio"))

            def yoq(url, papka):
                raise self.bot.Berilmadi("login")
            self.bot.havoladan = yoq
            self.yubor({"text": "https://instagram.com/p/AbC/"})
            self.assertIn("bermadi", json.loads(self.kut("sendMessage"))["text"])
        finally:
            self.bot.havoladan = asl
        for u in ("https://evil.com/instagram.com/reel/x/", "http://127.0.0.1/reel/x", "https://instagram.com.evil.com/reel/x/"):
            self.assertIsNone(self.bot.HAVOLA.search(u))

    def test_begona_va_takror(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.yubor({"text": "/start"}, sir="xato")
        e.exception.close()
        self.yubor({"text": "/start"}, n=7777); self.yubor({"text": "/start"}, n=7777); time.sleep(0.6)
        self.assertEqual(len([1 for k, _ in self.kelgan if k == "sendMessage"]), 1)
        self.kelgan.clear()


if __name__ == "__main__":
    unittest.main()
