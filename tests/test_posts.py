import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

from inbox import posts, store

TZ = posts.TZ
NOW = datetime(2026, 11, 28, 15, 0, tzinfo=TZ)  # Toshkent 15:00


class ParseTest(unittest.TestCase):
    def test_full_date(self):
        when, text = posts.parse("/post 2026-11-30 18:00 Salom kanal", NOW)
        self.assertEqual(when.astimezone(TZ).strftime("%Y-%m-%d %H:%M"), "2026-11-30 18:00")
        self.assertEqual(text, "Salom kanal")

    def test_time_only_later_today_and_tomorrow(self):
        when, _ = posts.parse("/post 18:00 bugun", NOW)
        self.assertEqual(when.astimezone(TZ).day, 28)
        when, _ = posts.parse("/post 09:00 ertaga", NOW)
        self.assertEqual(when.astimezone(TZ).day, 29)

    def test_now_and_multiline(self):
        when, text = posts.parse("/post hozir 1-qator\n2-qator", NOW)
        self.assertEqual(when, NOW.astimezone(timezone.utc))
        self.assertEqual(text, "1-qator\n2-qator")

    def test_rejects_placeholder_and_past_and_garbage(self):
        for bad in ["/post 18:00 Bu yerga bugungi tahlilingizni yozing",
                    "/post 2026-11-01 10:00 eski",
                    "/post ertaga salom",
                    "/post 18:00 "]:
            with self.assertRaises(ValueError, msg=bad):
                posts.parse(bad, NOW)


class FakeChannel:
    enabled = True

    def __init__(self, fail=False):
        self.sent, self.fail = [], fail

    def send(self, p):
        if self.fail:
            raise RuntimeError("chat not found")
        self.sent.append(p["id"])


class SendTest(unittest.TestCase):
    def setUp(self):
        self.state = {}
        self.now = datetime(2026, 11, 28, 10, 0, tzinfo=timezone.utc)
        posts.add(self.state, self.now - timedelta(minutes=5), "vaqti keldi")
        posts.add(self.state, self.now + timedelta(hours=2), "hali erta")
        posts.add(self.state, self.now - timedelta(hours=30), "juda eski")

    def test_sends_only_due_and_skips_stale(self):
        ch = FakeChannel()
        with mock.patch.object(store, "now", return_value=self.now):
            notes = posts.send_due(self.state, ch)
        self.assertEqual(ch.sent, [1])
        st = {p["id"]: p["status"] for p in self.state["posts"]}
        self.assertEqual(st, {1: "sent", 2: "pending", 3: "skipped"})
        self.assertTrue(any("yuborildi" in n for n in notes))
        with mock.patch.object(store, "now", return_value=self.now):
            posts.send_due(self.state, ch)
        self.assertEqual(ch.sent, [1])  # takror yuborilmaydi

    def test_failure_retries_then_gives_up(self):
        ch = FakeChannel(fail=True)
        with mock.patch.object(store, "now", return_value=self.now):
            for _ in range(5):
                posts.send_due(self.state, ch)
        self.assertEqual(self.state["posts"][0]["status"], "failed")

    def test_cancel_and_listing(self):
        self.assertTrue(posts.cancel(self.state, 2))
        self.assertFalse(posts.cancel(self.state, 2))
        self.assertNotIn("hali erta", posts.listing(self.state))


if __name__ == "__main__":
    unittest.main()
