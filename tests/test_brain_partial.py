import unittest
from unittest import mock

from inbox import brain, llm


def msg(k):
    return {"key": k, "source": "instagram", "account": "a", "author": "?", "text": "zo'r"}


class Partial(unittest.TestCase):
    def test_partial_decisions_kept(self):
        def some(prompt, validate):
            d = {"items": [{"id": "a", "reply": "rahmat"}]}
            validate(d)
            return d
        with mock.patch.object(llm, "ask_json", some):
            self.assertEqual(list(brain.decide([msg("a"), msg("b")])), ["a"])  # «b» keyingi safarga qoladi

    def test_no_decisions_rejected(self):
        def none(prompt, validate):
            validate({"items": [{"id": "z"}]})
        with mock.patch.object(llm, "ask_json", none):
            with self.assertRaises(ValueError):
                brain.decide([msg("a")])


if __name__ == "__main__":
    unittest.main()
