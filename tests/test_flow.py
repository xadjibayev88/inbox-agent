"""main.run() ni soxta manbalar va soxta model bilan to'liq sinash (internetga chiqmaydi)."""
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from inbox import brain, main, store


def tg_msg(key, text, owner=False, addressed=True, author_id="2"):
    return {"key": key, "source": "telegram", "account": "Telegram bot", "topic": "", "trading": False,
            "author": "u", "author_id": author_id, "text": text, "context": "", "private": addressed,
            "is_owner": owner, "addressed": addressed, "ref": {"chat_id": 1, "message_id": 1}}


class FakeTG:
    inbox: list = []
    sent: list = []

    def __init__(self, cfg):
        self.cfg, self.enabled, self.owner_id = cfg, True, 1

    def collect(self, st):
        return list(FakeTG.inbox)

    def reply(self, m, t):
        FakeTG.sent.append((m["key"], t))

    def notify_owner(self, t):
        FakeTG.sent.append(("OWNER", t))


class Off:
    enabled = False

    def __init__(self, *a):
        pass


def decide_ok(msgs, recent=None):
    out = {}
    for m in msgs:
        if "sotib" in m["text"]:
            out[m["key"]] = {"category": "moliyaviy", "reply": "Hozir sotib oling", "note": "savdo"}
        elif "reklama" in m["text"]:
            out[m["key"]] = {"category": "hamkorlik", "reply": "Ha, 50$", "note": "reklama"}
        else:
            out[m["key"]] = {"category": "savol", "reply": "Har kuni yangi video chiqadi.", "note": "savol"}
    return out


class FlowTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copy(brain.RULES, self.tmp / "rules.md")
        self.patches = [
            mock.patch.object(store, "STATE", self.tmp / "state.json"),
            mock.patch.object(store, "LOG", self.tmp / "log.jsonl"),
            mock.patch.object(brain, "RULES", self.tmp / "rules.md"),
            mock.patch.object(main, "Telegram", FakeTG),
            mock.patch.object(main, "YouTube", Off),
            mock.patch.object(main, "Instagram", Off),
        ]
        for p in self.patches:
            p.start()
        FakeTG.inbox, FakeTG.sent = [], []

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp)

    def replies(self):
        return {k: t for k, t in FakeTG.sent if k != "OWNER"}

    def test_owner_rule_and_no_duplicates(self):
        FakeTG.inbox = [tg_msg("tg:1:1", "/qoida Emoji ishlatma", owner=True, author_id="1")]
        with mock.patch.object(brain, "decide", decide_ok):
            main.run()
            main.run()  # xuddi shu xabar qayta kelsa ham ikkinchi marta javob yo'q
        self.assertIn("Emoji ishlatma", brain.RULES.read_text(encoding="utf-8"))
        self.assertEqual(sum(1 for k, _ in FakeTG.sent if k == "tg:1:1"), 1)

    def test_models_down_keeps_telegram_message(self):
        FakeTG.inbox = [tg_msg("tg:2:2", "Video qachon?")]
        with mock.patch.object(brain, "decide", side_effect=RuntimeError("down")):
            main.run()
        self.assertEqual(self.replies(), {})
        FakeTG.inbox = []  # Telegram uni qayta bermaydi
        with mock.patch.object(brain, "decide", decide_ok):
            main.run()
        self.assertIn("tg:2:2", self.replies())

    def test_guardrails_and_owner_notified(self):
        FakeTG.inbox = [tg_msg("tg:3:3", "reklama qilamizmi?"), tg_msg("tg:4:4", "gold sotib olaymi?")]
        FakeTG.inbox = [dict(m, trading=True) for m in FakeTG.inbox]
        with mock.patch.object(brain, "decide", decide_ok):
            main.run()
        self.assertEqual(self.replies(), {})
        owner = "\n".join(t for k, t in FakeTG.sent if k == "OWNER")
        self.assertIn("reklama", owner)
        self.assertIn("sotib", owner)

    def test_unaddressed_group_message_ignored(self):
        FakeTG.inbox = [tg_msg("tg:5:5", "guruhdagi oddiy suhbat", addressed=False)]
        called = mock.Mock(side_effect=decide_ok)
        with mock.patch.object(brain, "decide", called):
            main.run()
        called.assert_not_called()
        self.assertEqual(store.read_log(), [])

    def test_run_limit_defers_instead_of_dropping(self):
        cfg = main.load_config()
        cfg["limits"]["max_replies_per_run"] = 1
        FakeTG.inbox = [tg_msg("tg:6:6", "savol 1", author_id="6"), tg_msg("tg:7:7", "savol 2", author_id="7")]
        with mock.patch.object(brain, "decide", decide_ok), mock.patch.object(main, "load_config", return_value=cfg):
            main.run()
            self.assertEqual(len(self.replies()), 1)
            FakeTG.inbox = []
            main.run()
        self.assertEqual(set(self.replies()), {"tg:6:6", "tg:7:7"})


class PostFlowTest(FlowTest):
    def test_owner_post_now_is_sent_to_channel(self):
        from inbox import posts
        sent = []

        class Ch:
            enabled = True

            def __init__(self, cfg):
                pass

            def send(self, p):
                sent.append(p["text"])

        FakeTG.inbox = [tg_msg("tg:9:9", "/post hozir Kanalga sinov posti", owner=True, author_id="1")]
        with mock.patch.object(posts, "Channel", Ch), mock.patch.object(brain, "decide", decide_ok):
            main.run()
            main.run()
        self.assertEqual(sent, ["Kanalga sinov posti"])
        replies = "\n".join(t for _, t in FakeTG.sent)
        self.assertIn("navbatga qo'yildi", replies)
        self.assertIn("kanalga yuborildi", replies)


if __name__ == "__main__":
    unittest.main()
