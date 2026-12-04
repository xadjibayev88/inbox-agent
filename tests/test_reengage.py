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


if __name__ == "__main__":
    unittest.main()
