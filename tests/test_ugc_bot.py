"""Video-bot: kimdan nima qabul qilinadi va qanday ish boshlanadi (tarmoqsiz)."""
import os
import unittest
from unittest import mock

os.environ.setdefault("BRAIN_KEY", "sinov-kaliti")
from ugc import bot  # noqa: E402

REAL_API = bot.api
CH = {"id": 7, "type": "private"}


def msg(i=1, **k):
    return {"message_id": i, "from": {"id": 7}, "chat": CH, **k}


class Bot(unittest.TestCase):
    def setUp(self):
        self.sent, self.jobs = [], []
        self.updates = []

        def api(method, files=None, **p):
            if method == "getUpdates":
                return self.updates.pop(0) if self.updates else []
            self.sent.append((method, p))
            return {"message_id": 100 + len(self.sent)}
        for p in (mock.patch.object(bot, "api", api), mock.patch.object(bot, "dispatch", self.jobs.append),
                  mock.patch.dict(os.environ, {"BRAIN_KEY": "sinov-kaliti", "TELEGRAM_OWNER_ID": "7", "UGC_BOT_TOKEN": "x", "TG_API_ID": "", "TG_API_HASH": ""})):
            p.start()
            self.addCleanup(p.stop)

    def run_updates(self, *batches):
        self.updates = [[{"update_id": n * 10 + i, "message": m} for i, m in enumerate(b)] for n, b in enumerate(batches)]
        clock = iter([0.0] * (len(batches) + 2) + [1e9] * 99)
        with mock.patch.object(bot.time, "time", lambda: next(clock)), \
             mock.patch.object(bot.accept, "__defaults__", (self.jobs.append,)), mock.patch.object(bot.text, "__defaults__", (self.jobs.append,)):
            bot.listen(1)

    def video(self, i=1, mb=5, **k):
        return msg(i, video={"file_id": f"F{i}", "file_size": mb * 1048576}, **k)

    def test_video_starts_job_with_note(self):
        self.run_updates([self.video(caption="2 ta reel")])
        j = self.jobs[0]
        self.assertEqual((j["mode"], j["note"], j["vids"][0]["file"], j["chat"]), ("new", "2 ta reel", "F1", 7))
        self.assertRegex(j["id"], r"^u\d{4}[a-z0-9]{3}$")

    def test_album_is_one_job(self):
        self.run_updates([self.video(3, media_group_id="g"), self.video(2, media_group_id="g")])
        self.assertEqual([[v["file"] for v in j["vids"]] for j in self.jobs], [["F2", "F3"]])

    def test_stranger_and_group_ignored(self):
        self.run_updates([dict(self.video(), **{"from": {"id": 8}}), dict(self.video(), chat={"id": -5, "type": "supergroup"})])
        self.assertEqual((self.jobs, [m for m, _ in self.sent if m == "sendMessage"]), ([], []))

    def test_big_video_explained_or_accepted_with_api_keys(self):
        self.run_updates([self.video(mb=27)])
        self.assertEqual(self.jobs, [])
        self.assertIn("27 MB", self.sent[-1][1]["text"])
        with mock.patch.dict(os.environ, {"TG_API_ID": "1", "TG_API_HASH": "h"}):
            self.run_updates([self.video(mb=27)])
        self.assertEqual(len(self.jobs), 1)

    def test_reply_to_reel_is_edit(self):
        self.run_updates([msg(9, text="ilmoqni o'zgartir", reply_to_message={"caption": "🎬 2/4 · AIGA PORA\n⏱ 22 s · #u1224k3x"})])
        j = self.jobs[0]
        self.assertEqual((j["mode"], j["id"], j["reel"], j["note"]), ("edit", "u1224k3x", 2, "ilmoqni o'zgartir"))

    def test_plain_text_gets_help(self):
        self.run_updates([msg(text="/start")], [msg(2, text="salom")])
        self.assertEqual(self.jobs, [])
        self.assertEqual(sum("Menga videoni tashlang" in p.get("text", "") for _, p in self.sent), 2)

    def test_payload_is_encrypted(self):
        s = bot.seal({"note": "maxfiy gap", "chat": 7})
        self.assertNotIn("maxfiy", s)
        self.assertEqual(bot.unseal(s)["note"], "maxfiy gap")

    def test_token_never_in_errors(self):
        with mock.patch.object(bot.requests, "post", side_effect=bot.requests.ConnectionError("botSECRET")), \
             mock.patch.object(bot.time, "sleep"), self.assertRaises(RuntimeError) as e:
            REAL_API("getMe")
        self.assertNotIn("SECRET", str(e.exception))


if __name__ == "__main__":
    unittest.main()
