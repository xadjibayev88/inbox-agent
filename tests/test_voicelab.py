"""VoiceLab ovozi: gaplarga bo'lish, teglar, ovoz tanlash, so'z vaqtlari va xatolar (tarmoqsiz)."""
import array
import io
import json
import math
import subprocess
import sys
import unittest
import wave
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "office"))
import voice  # noqa: E402
import voicelab as vl  # noqa: E402


def tone(sec: float, quiet: float = 0.3) -> bytes:
    pad = [0] * int(quiet * vl.RATE)
    pcm = array.array("h", pad + [int(9000 * math.sin(i / 8)) for i in range(int(sec * vl.RATE))] + pad)
    out = io.BytesIO()
    with wave.open(out, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(vl.RATE); f.writeframes(pcm.tobytes())
    return out.getvalue()


class Res:
    def __init__(self, code=200, data=None, content=b"", headers=None):
        self.status_code, self._d, self.content, self.headers = code, data, content, headers or {}
        self.text = json.dumps(data) if data is not None else ""

    def json(self):
        return self._d


# Haqiqiy javobda (2026-12-26) language=uz so'ralsa ham boshqa til ovozlari qaytadi.
VOICES = [{"id": "v0", "name": "Adam", "gender": "male", "language": "fr", "category": "narration"},
          {"id": "v1", "name": "Sardor", "gender": "male", "language": "uz", "category": "narration"},
          {"id": "v2", "name": "Lola", "gender": "female", "language": "uz"},
          {"id": "v3", "name": "Jasur", "gender": "male", "language": "uz"}]


class Http:
    """Soxta VoiceLab: tarmoqqa chiqmaydi."""
    def __init__(self, posts=None):
        self.sent, self.posts = [], posts or []

    def get(self, url, headers=None, params=None, timeout=None):
        if url.endswith("/v1/tts/languages"):
            return Res(data={"models": [{"id": "lison", "languages": ["uz"]}, {"id": "lison-v2", "languages": ["en", "uz"]}]})
        if url.endswith("/v1/voices"):
            page = (params or {}).get("page", 1)
            return Res(data={"data": VOICES[page - 1:page], "pagination": {"has_next": page < len(VOICES)}})   # haqiqiy javobdek sahifalangan
        if url.startswith("https://audio"):
            assert headers is None      # imzolangan havolaga kalit ketmasin
            return Res(content=tone(1))
        return Res(data={"status": "completed", "audio_url": "https://audio/x"})

    def post(self, url, headers, json, timeout):
        self.sent.append((headers, json))
        return self.posts.pop(0) if self.posts else Res(content=tone(1))


TEXT = "[excited] Koreys tilini o'rganasizmi? Bugun boshlang.\n[warmly] Go Topic — har kuni besh daqiqa, bepul."


class VoiceLabTest(unittest.TestCase):
    def test_gaplar_va_teglar(self):
        parts = vl.sentences(TEXT)
        self.assertEqual(len(parts), 3)
        self.assertEqual(vl.adapt_tags(parts, "lison-v2")[1], "[excited] Bugun boshlang.")
        self.assertTrue(vl.adapt_tags(parts, "lison-v2")[2].startswith("[calm] Go Topic"))
        self.assertNotIn("[", " ".join(vl.adapt_tags(parts, "lison")))

    def test_qisqa_gap_qoshiladi(self):
        self.assertEqual(vl.sentences("Voy! Bu juda oson ekan."), ["Voy! Bu juda oson ekan."])

    def test_sardor_tanlanmaydi(self):
        self.assertEqual(vl.Client("k", Http()).choose()[1]["name"], "Jasur")

    def test_faqat_ozbek_ovozi(self):
        with self.assertRaises(vl.VoiceLabError):
            vl.pick_voice(VOICES[:2])

    def test_suniy_hikoyachi_ovoz_birinchi(self):
        amir = {"id": "v9", "name": "Zafar", "gender": "male", "language": "uz", "category": "Narration", "description": "An original synthetic adult voice"}
        self.assertEqual(vl.pick_voice([*VOICES, amir])["id"], "v9")

    def test_soz_vaqtlari(self):
        http = Http()
        wav, words, who = vl.narrate(TEXT, "k", vl.Client("k", http))
        self.assertEqual([w["w"] for w in words], vl.plain(TEXT).split())
        self.assertTrue(all(w["a"] < w["b"] for w in words))
        self.assertTrue(all(a["b"] <= b["a"] for a, b in zip(words, words[1:])))
        with wave.open(io.BytesIO(wav)) as f:
            self.assertAlmostEqual(f.getnframes() / vl.RATE, 3 * 1.08 + 2 * vl.PAUSE, delta=0.05)   # sukut olib tashlangan
        self.assertIn("Jasur", who)
        self.assertEqual(len({h["Idempotency-Key"] for h, _ in http.sent}), 3)

    def test_navbatdagi_ish_kutiladi(self):
        c = vl.Client("k", Http([Res(202, {"status_url": "/v1/tts/generations/1"})]), sleep=lambda s: None)
        self.assertGreater(len(c.say("Salom", "lison", "v3")), 1000)

    def test_band_bolsa_qayta_urinadi_kredit_tugasa_yoq(self):
        http = Http([Res(503, {"error": {"code": "overloaded"}}), Res(content=tone(1))])
        vl.Client("k", http, sleep=lambda s: None).say("Salom", "lison", "v3")
        self.assertEqual(len(http.sent), 2)
        http = Http([Res(402, {"error": {"code": "insufficient_credits"}})])
        with self.assertRaisesRegex(vl.VoiceLabError, "limit"):
            vl.Client("k", http).say("Salom", "lison", "v3")
        self.assertEqual(len(http.sent), 1)

    def test_uzun_matn_yuborilmaydi(self):
        http = Http()
        with self.assertRaises(vl.VoiceLabError):
            vl.narrate("a" * 1501, "k", vl.Client("k", http))
        self.assertEqual(http.sent, [])


class VoicePyTest(unittest.TestCase):
    def run_main(self, tmp, env):
        with mock.patch.dict("os.environ", env, clear=False), mock.patch.object(sys, "argv", ["voice.py", str(tmp)]):
            return voice.main()

    def test_kalitsiz_ovozsiz(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "voice.txt").write_text(TEXT, encoding="utf-8")
            self.assertEqual(self.run_main(d, {"VOICELAB_API_KEY": "", "ELEVENLABS_API_KEY": ""}), 0)
            self.assertFalse((Path(d) / "voice.mp3").exists())

    def test_voicelab_birinchi_xato_bolsa_zaxira(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "voice.txt").write_text(TEXT, encoding="utf-8")
            env = {"VOICELAB_API_KEY": "a", "ELEVENLABS_API_KEY": "b"}
            with mock.patch.object(vl, "narrate", return_value=(tone(2), [{"w": "Salom", "a": 0, "b": 1}], "Jasur")):
                self.assertEqual(self.run_main(d, env), 0)
            dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{d}/voice.mp3"],
                                 capture_output=True, text=True).stdout
            self.assertAlmostEqual(float(dur), 2.6, delta=0.15)
            with mock.patch.object(vl, "narrate", side_effect=vl.VoiceLabError("402")), mock.patch.object(voice, "by_elevenlabs", return_value=0) as z:
                self.assertEqual(self.run_main(d, env), 0)
                z.assert_called_once()


if __name__ == "__main__":
    unittest.main()
