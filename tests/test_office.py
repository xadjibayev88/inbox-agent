import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from inbox import publish, store

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "office"))
import tools  # noqa: E402

NOW = store.parse("2026-11-29T16:00:00Z")


class PublishTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for i, at in (("a", "2026-11-29T15:00:00Z"), ("b", "2026-11-29T18:00:00Z")):
            (self.tmp / f"{i}.json").write_text(json.dumps({
                "id": i, "app": "voila", "url": "u", "publish_at": at,
                "platforms": ["instagram", "telegram"]}))
        self.p = [mock.patch.object(publish, "READY", self.tmp), mock.patch.object(store, "now", return_value=NOW)]
        for p in self.p:
            p.start()

    def tearDown(self):
        for p in self.p:
            p.stop()
        shutil.rmtree(self.tmp)

    def test_only_due_items_and_missing_keys_reported_once(self):
        state = {}
        ig = mock.Mock(return_value="m1")
        tg = mock.Mock(side_effect=LookupError("TG_CHANNEL_VOILA yo'q"))
        with mock.patch.dict(publish.PLATFORMS, {"instagram": ig, "telegram": tg}):
            n1 = publish.publish_due(state)
            n2 = publish.publish_due(state)
        self.assertEqual(ig.call_count, 1)  # faqat vaqti kelgan "a", bir marta
        self.assertTrue(state["videos"]["a"]["instagram"]["done"])
        self.assertNotIn("b", state["videos"])
        self.assertEqual(sum("TG_CHANNEL_VOILA" in n for n in n1 + n2), 1)

    def test_lost_state_does_not_repost(self):
        # Shifrlangan holat yo'qolsa ham (parallel ishga tushish), belgi fayli qayta joylashga yo'l qo'ymaydi.
        ig = mock.Mock(return_value="m1")
        tg = mock.Mock(side_effect=LookupError("yo'q"))
        with mock.patch.dict(publish.PLATFORMS, {"instagram": ig, "telegram": tg}):
            publish.publish_due({})
            publish.publish_due({})  # yangi, bo'sh holat — xuddi saqlanmay qolgandek
        self.assertEqual(ig.call_count, 1)
        self.assertTrue((self.tmp / ".posted" / "a.instagram").exists())

    def test_one_video_per_app_per_run_oldest_first(self):
        import json as _j
        for vid, at in (("z-intro", "2026-11-01T00:00:00Z"), ("y-next", "2026-11-02T00:00:00Z")):
            (publish.READY / f"{vid}.json").write_text(_j.dumps({"id": vid, "app": "gotopic", "url": "u", "publish_at": at, "platforms": ["instagram"]}), encoding="utf-8")
        state = {}
        ig = mock.Mock(return_value="m")
        with mock.patch.dict(publish.PLATFORMS, {"instagram": ig}):
            publish.publish_due(state)
            first = [c.args[0]["id"] for c in ig.call_args_list if c.args[0]["app"] == "gotopic"]
            publish.publish_due(state)
            both = [c.args[0]["id"] for c in ig.call_args_list if c.args[0]["app"] == "gotopic"]
        self.assertEqual(first, ["z-intro"])
        self.assertEqual(both, ["z-intro", "y-next"])

    def test_errors_retry_then_stop_and_cancel(self):
        state = {}
        ig = mock.Mock(side_effect=RuntimeError("Instagram 500"))
        tg = mock.Mock(return_value="1")
        with mock.patch.dict(publish.PLATFORMS, {"instagram": ig, "telegram": tg}):
            for _ in range(5):
                publish.publish_due(state)
        self.assertEqual(ig.call_count, publish.MAX_TRIES)
        state2 = {"videos": {"a": {"cancelled": True}}}
        with mock.patch.dict(publish.PLATFORMS, {"instagram": ig, "telegram": tg}):
            publish.publish_due(state2)
        self.assertEqual(tg.call_count, 1)  # faqat birinchi holatdagi, bekor qilingan emas


class PlanCheckTest(unittest.TestCase):
    def check(self, jobs):
        with mock.patch.object(tools, "plan", return_value={"jobs": jobs}):
            tools.check_plan()

    def good(self, **kw):
        return {"id": "20261129-voila-1", "app": "voila", "idea": "x", "publish_at": "2026-11-29 20:00",
                "duration": 20, **kw}

    def test_valid(self):
        self.check([self.good(), self.good(id="20261129-gotopic-1", app="gotopic")])

    def test_rejects_bad(self):
        for bad in ([], [self.good(app="trading")], [self.good(duration=90)], [self.good(publish_at="ertaga")],
                    [self.good(), self.good()], [self.good(platforms=["tiktok"])], [self.good(id="../x")]):
            with self.assertRaises(SystemExit, msg=str(bad)):
                self.check(bad)


if __name__ == "__main__":
    unittest.main()


class StudioToolsTest(unittest.TestCase):
    def test_ready_reads_job_json_and_survives_bad_time(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "jobs" / "20261129-s1017-voila-1").mkdir(parents=True)
            (tmp / "jobs" / "20261129-s1017-voila-1" / "job.json").write_text(json.dumps(
                {"id": "20261129-s1017-voila-1", "app": "voila", "idea": "x", "publish_at": "ertaga kechqurun"}))
            (tmp / "jobs" / "20261129-s1017-voila-1" / "caption.txt").write_text("Tavsif")
            with mock.patch.object(tools, "OFFICE", tmp):
                tools.ready("20261129-s1017-voila-1", "https://u")
            item = json.loads((tmp / "ready" / "20261129-s1017-voila-1.json").read_text())
            self.assertEqual(item["caption"], "Tavsif")
            self.assertTrue(item["publish_at"].endswith("15:00:00Z"))  # 20:00 Toshkent
        finally:
            shutil.rmtree(tmp)


class LessonsTest(unittest.TestCase):
    def test_merge_dedupes_and_marks(self):
        import os
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "office"))
        import lessons
        tmp = Path(tempfile.mkdtemp()); cwd = os.getcwd()
        try:
            (tmp / "brain").mkdir(); (tmp / "office" / "jobs" / "20261129-a").mkdir(parents=True)
            (tmp / "brain" / "video-brain.md").write_text("# V\n\n## Darslar\n- 2026-11-28: eski dars\n")
            (tmp / "office" / "jobs" / "20261129-a" / "lessons-video.md").write_text("- yangi dars bitta\n- yangi dars bitta\n")
            os.chdir(tmp)
            self.assertEqual(lessons.merge("lessons-video.md", "brain/video-brain.md"), 1)
            self.assertTrue((tmp / "office" / "jobs" / "20261129-a" / "lessons-video.merged.md").exists())
            self.assertIn("eski dars", (tmp / "brain" / "video-brain.md").read_text())
        finally:
            os.chdir(cwd); shutil.rmtree(tmp)


class PublishPriorityAndDeadTokenTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for vid, at, pr in (("old", "2026-11-01T00:00:00Z", 0), ("promo", "2026-11-29T15:00:00Z", 1)):
            (self.tmp / f"{vid}.json").write_text(json.dumps({"id": vid, "app": "gotopic", "url": "u", "publish_at": at,
                                                               "platforms": ["instagram"], "priority": pr}))
        self.p = [mock.patch.object(publish, "READY", self.tmp), mock.patch.object(store, "now", return_value=NOW)]
        for p in self.p:
            p.start()

    def tearDown(self):
        for p in self.p:
            p.stop()
        shutil.rmtree(self.tmp)

    def test_priority_item_goes_first(self):
        ig = mock.Mock(return_value="m")
        with mock.patch.dict(publish.PLATFORMS, {"instagram": ig}):
            publish.publish_due({})
        self.assertEqual([c.args[0]["id"] for c in ig.call_args_list], ["promo"])

    def test_dead_token_waits_without_spending_tries(self):
        bad = mock.Mock(ok=False, status_code=400,
                        text='{"error":{"message":"Error validating access token: session invalidated","code":190}}')
        state = {}
        with mock.patch.dict("os.environ", {"IG_TOKEN_GOTOPIC": "t"}), \
                mock.patch.object(publish.igapi, "url", return_value="x"), \
                mock.patch.object(publish.requests, "post", return_value=bad), \
                mock.patch.object(publish, "_live_url", return_value="u"):
            for _ in range(publish.MAX_TRIES + 2):
                publish.publish_due(state)
        st = state["videos"]["promo"]["instagram"]
        self.assertFalse(st.get("done"))
        self.assertEqual(st.get("tries", 0), 0)
        self.assertTrue(st.get("missing_reported"))
