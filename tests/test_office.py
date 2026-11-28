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
