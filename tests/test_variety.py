import random
import tempfile
import unittest
from pathlib import Path

from inbox import hangul, tarjima, variety

KNAME = "Koreyada tug'ilganingizda ismingiz nima bo'lardi?"


class Variety(unittest.TestCase):
    def setUp(self):
        variety._recent.clear(); variety._lines.clear(); variety._pool.clear()
        self.rnd = random.Random(7)

    def test_pick_does_not_return_recent(self):
        opts = [str(i) for i in range(20)]
        got = [variety.pick("x", opts, self.rnd) for _ in range(200)]
        for i in range(15, 200):
            self.assertNotIn(got[i], got[i - 15:i])

    def test_memory_survives_restart(self):
        old = variety.FILE
        with tempfile.TemporaryDirectory() as d:
            variety.FILE = Path(d) / "v.json"
            try:
                seen = [variety.pick("x", list("abcdefgh"), self.rnd) for _ in range(6)]
                variety.save(); variety._recent.clear(); variety.load()
                self.assertNotIn(variety.pick("x", list("abcdefgh"), self.rnd), seen)
            finally:
                variety.FILE = old

    def test_model_lines_are_checked(self):
        bad = ["Sizga sovg'a beramiz, kuting", "Kiring https://x.uz hoziroq ko'ring", "Bu 대박 gap bo'ldi rostdan", "Qisqa",
               "Ho'ri bugun ramyon pishirishni o'rganyapti", "Ho'ri bugun ramyon pishirishni yaxshi o'rganyapti"]
        self.assertEqual(variety.clean(bad, []), ["Ho'ri bugun ramyon pishirishni o'rganyapti"])

    def test_model_failure_keeps_replying(self):
        def ask(*_):
            raise RuntimeError("band")
        with self.assertRaises(RuntimeError):
            variety.refill(ask)
        self.assertTrue(hangul.reply_for("Malika", self.rnd))

    def test_neighbouring_replies_differ(self):
        for make in (lambda: hangul.reply_for("Malika", self.rnd), lambda: hangul.kname_fallback("zo'r", self.rnd),
                     lambda: tarjima.nudge(self.rnd, "😂😂"), lambda: tarjima.compose("gul", "꽃", "kkot", self.rnd)):
            r = [make() for _ in range(40)]
            for i in range(5, 40):
                self.assertNotIn(r[i], r[i - 5:i])
            self.assertGreater(len(set(r)), 30)

    def test_questions_go_to_the_model(self):
        self.assertEqual(hangul.fast_reply(KNAME, "Ilova qayerda?"), "")
        self.assertTrue(hangul.fast_reply(KNAME, "salom"))


if __name__ == "__main__":
    unittest.main()
