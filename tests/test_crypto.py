import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from inbox import store


class CryptoTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.p = [mock.patch.object(store, "STATE", self.tmp / "state.json"),
                  mock.patch.object(store, "LOG", self.tmp / "log.jsonl")]
        for p in self.p:
            p.start()

    def tearDown(self):
        for p in self.p:
            p.stop()
        shutil.rmtree(self.tmp)

    def test_encrypted_files_unreadable_without_key(self):
        with mock.patch.dict(os.environ, {"BRAIN_KEY": "uzun-maxfiy-parol-123456789"}):
            store.save_state({"seen": {"a": store.iso()}})
            store.append_log([{"ts": store.iso(), "text": "Maxfiy xabar Alisher"}])
            self.assertEqual(store.load_state()["seen"].keys(), {"a"})
            self.assertEqual(store.read_log()[0]["text"], "Maxfiy xabar Alisher")
        raw = (self.tmp / "log.jsonl.enc").read_bytes()
        self.assertNotIn(b"Alisher", raw)
        self.assertFalse((self.tmp / "log.jsonl").exists())
        self.assertFalse((self.tmp / "state.json").exists())

    def test_actions_without_key_refuses_plaintext(self):
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "true", "BRAIN_KEY": ""}):
            with self.assertRaises(RuntimeError):
                store.save_state({})


if __name__ == "__main__":
    unittest.main()
