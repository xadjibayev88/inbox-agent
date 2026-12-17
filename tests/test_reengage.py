import unittest
from unittest import mock

from inbox import fast, hangul
from inbox.instagram import Instagram

ME = "gotopic.uz"


class FakeIG(Instagram):
    def __init__(self, pages):
        super().__init__({"name": ME, "token_env": "X", "reengage": {
            "from": "2026-12-04T06:00:00Z", "until": "2099-01-01T00:00:00Z"}})
        self.me = {"username": ME}
        self.pages = pages

    def _req(self, method, path, **kw):
        after = (kw.get("params") or {}).get("after", "")
        return self.pages[(path, after)]


class Reengage(unittest.TestCase):
    def test_pages_and_selection(self):
        old = {"data": [{"username": ME, "timestamp": "2026-12-01T00:00:00+0000"}]}
        new = {"data": [{"username": ME, "timestamp": "2026-12-04T07:00:00+0000"}]}
        ig = FakeIG({
            ("me/media", ""): {"data": [{"id": "m1", "caption": "O'yinlar"},
                                        {"id": "m2", "caption": "Koreyada tug'ilganingizda ismingiz nima bo'lardi?"}]},
            ("m1/comments", ""): {"data": [{"id": "a", "username": "u1", "text": "zo'r"},
                                           {"id": "b", "username": "u2", "text": "salom", "replies": old}],
                                  "paging": {"cursors": {"after": "P2"}, "next": "x"}},
            ("m1/comments", "P2"): {"data": [{"id": "c", "username": "u3", "text": "ha", "replies": new},
                                             {"id": "d", "username": ME, "text": "rahmat"}]},
        })
        with mock.patch("inbox.store.now", return_value=hangul and __import__("inbox.store").store.parse("2026-12-05T00:00:00Z")):
            msgs = ig._collect_reengage(None)
        self.assertEqual([m["key"] for m in msgs], ["ig:c:a", "ig:r:b"])
        self.assertTrue(msgs[1]["reengage"])
        # «from» kelmasa har izoh alohida muallif — kunlik limit hammaga umumiy bo'lib qolmasin
        self.assertEqual(len({m["author_id"] for m in msgs}), len(msgs))

    def test_kname_fallback_always_answers(self):
        cap = "Koreyada tug'ilganingizda ismingiz nima bo'lardi?"
        self.assertIn("🇰🇷", hangul.fast_reply(cap, "Pak Min jun"))
        self.assertTrue(hangul.fast_reply(cap, "😂😂😂"))
        self.assertEqual(hangul.fast_reply(cap, "   "), "")

    def test_hour_cap(self):
        fast._sent_at[:] = [__import__("time").time()] * fast.MAX_PER_HOUR
        self.assertTrue(fast.hour_full())
        fast._sent_at.clear()
        self.assertFalse(fast.hour_full())

    def test_no_username_replies_once_per_comment(self):
        # Live tokenda izohlarda username yo'q: har aylanishda o'sha izohga qayta javob bormasin
        cap = "Koreyada tug'ilganingizda ismingiz nima bo'lardi?"
        ig = FakeIG({("me", ""): {"username": ME},
                     ("me/media", ""): {"data": [{"id": "m9", "caption": cap}]},
                     ("m9/comments", ""): {"data": [{"id": f"n{i}", "text": "Javohir"} for i in range(5)]}})
        sent = []
        ig.reply = lambda m, t: sent.append(m["ref"]["id"])
        fast._replied.clear()
        fast._sent_at.clear()
        for _ in range(8):  # aylanishlar ko'p bo'lsa ham
            fast.run_account(ig)
        self.assertEqual(sorted(sent), [f"n{i}" for i in range(5)])  # 5 ta izoh — 5 ta javob, takrorsiz
        fast._replied.clear()
        fast._sent_at.clear()

    def test_translate_post_gets_turn_even_if_model_down(self):
        # 1 ta budjetni ism posti yeb qo'ymasin; model yiqilsa lug'atdagi so'zlarga baribir javob borsin
        ig = FakeIG({("me", ""): {"username": ME},
                     ("me/media", ""): {"data": [{"id": "k1", "caption": "Koreyada tug'ilganingizda ismingiz nima bo'lardi?"},
                                                 {"id": "t1", "caption": "Istalgan so'zni izohga yozing"}]},
                     ("k1/comments", ""): {"data": [{"id": f"k{i}", "text": "Javohir"} for i in range(9)]},
                     ("t1/comments", ""): {"data": [{"id": "x1", "text": "qorboboxon"}, {"id": "x2", "text": "rahmat"}]}})
        sent = []
        ig.reply = lambda m, t: sent.append(m["ref"]["id"])
        fast._replied.clear(), fast._sent_at.clear(), fast._tr_skip.clear()
        with mock.patch.object(fast, "MAX_PER_RUN", 1), mock.patch("inbox.llm.ask_json", side_effect=RuntimeError("429")):
            for _ in range(4):
                fast.run_once([ig])
        self.assertIn("x2", sent)  # lug'atdagi «rahmat»
        self.assertNotIn("x1", sent)  # model yo'q — o'tkazildi, qotib qolmadi
        self.assertEqual(len(sent), 4)
        fast._replied.clear(), fast._sent_at.clear(), fast._tr_skip.clear()

    def test_loop_exits_when_all_accounts_dead(self):
        class Dead:
            enabled, acc = True, {"name": "x"}

            def __init__(self, acc):
                pass

            def _req(self, *a, **k):
                raise RuntimeError("API access blocked")
        with mock.patch.object(fast, "Instagram", Dead), mock.patch("time.sleep") as sl:
            fast.main(["--loop", "60", "--minutes", "345"])
        self.assertEqual(sl.call_count, fast.MAX_DEAD_ROUNDS - 1)


if __name__ == "__main__":
    unittest.main()


class Tarjima(unittest.TestCase):
    def test_romanize_and_dict(self):
        from inbox import tarjima
        self.assertEqual(tarjima.romanize("감사합니다"), "gamsahamnida")
        self.assertEqual(tarjima.romanize("안녕하세요"), "annyonghaseyo")
        self.assertEqual(tarjima.lookup("rahmat"), "감사합니다")
        self.assertTrue(tarjima.is_post("Istalgan so’zni izohga yozing!"))
        self.assertEqual(tarjima.word_of("@ali Sevgi ❤️"), "sevgi")
        self.assertEqual(tarjima.word_of("bu juda uzun gap bo'lib yetti so'zdan iborat"), "")

    def test_translate_uses_model_only_for_missing(self):
        from inbox import tarjima
        with mock.patch("inbox.llm.ask_json", return_value={"items": [{"id": "b", "ko": "눈사람", "uz": "qorbobo", "ok": True}]}) as ask:
            out = tarjima.translate({"a": "rahmat", "b": "qorbobo"})
        self.assertEqual(out["a"]["ko"], "감사합니다")
        self.assertEqual(out["b"]["ko"], "눈사람")
        self.assertIn("qorbobo", ask.call_args[0][0])
        self.assertNotIn("rahmat", ask.call_args[0][0])
