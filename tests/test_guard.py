import unittest
from datetime import timedelta

from inbox import brain, store


def msg(**kw):
    base = {"key": "k", "source": "instagram", "account": "a", "author": "u", "author_id": "1",
            "text": "salom", "trading": False, "addressed": True}
    return {**base, **kw}


class GuardTest(unittest.TestCase):
    def test_spam_never_replied(self):
        r = brain.guard(msg(), {"category": "spam", "reply": "rahmat"})
        self.assertEqual(r["reply"], "")

    def test_partnership_goes_to_owner(self):
        r = brain.guard(msg(), {"category": "hamkorlik", "reply": "Albatta, narxi 100$"})
        self.assertEqual(r["reply"], "")
        self.assertTrue(r["notify"])

    def test_trading_advice_blocked(self):
        r = brain.guard(msg(trading=True), {"category": "moliyaviy", "reply": "EURUSD ni sotib oling, TP 1.10"})
        self.assertEqual(r["reply"], "")
        self.assertTrue(r["notify"])

    def test_links_blocked(self):
        r = brain.guard(msg(), {"category": "savol", "reply": "Bu yerda: https://example.com"})
        self.assertEqual(r["reply"], "")

    def test_unaddressed_group_message(self):
        r = brain.guard(msg(source="telegram", addressed=False), {"category": "savol", "reply": "Ha"})
        self.assertEqual(r["reply"], "")

    def test_long_reply_trimmed(self):
        r = brain.guard(msg(source="youtube"), {"category": "fikr", "reply": "so'z " * 300})
        self.assertLessEqual(len(r["reply"]), 401)

    def test_unknown_category(self):
        r = brain.guard(msg(), {"category": "nimadir", "reply": "Rahmat"})
        self.assertEqual(r["category"], "boshqa")
        self.assertEqual(r["reply"], "Rahmat")


class StoreTest(unittest.TestCase):
    def test_ts_parse_formats(self):
        a = store.ts_parse("2026-11-28T10:00:00+0000")
        b = store.ts_parse("2026-11-28T10:00:00Z")
        self.assertEqual(a, b)

    def test_window_first_run(self):
        st = {}
        _, first = store.window_start(st)
        self.assertTrue(first)
        since, first = store.window_start(st)
        self.assertFalse(first)
        self.assertGreater(since, store.now() - timedelta(days=8))


class JsonTest(unittest.TestCase):
    def test_extract_json_with_fence_and_trailing_comma(self):
        from inbox import llm
        d = llm.extract_json('```json\n{"items": [{"id": "1",},]}\n```')
        self.assertEqual(d["items"][0]["id"], "1")


if __name__ == "__main__":
    unittest.main()
