"""Ism → Hangul: «Ismingizni izohga yozing» postidagi izohlarga javob (egasi buyrug'i 2026-12-03)."""
import unittest
from unittest import mock

from inbox import brain, hangul, main
from tests.test_flow import FakeTG, FlowTest, tg_msg

CAPTION = "Ismingiz koreyscha qanday yoziladi? 🇰🇷\n\nMalika — 말리카"


class HangulTest(unittest.TestCase):
    def test_names_from_video(self):
        for lat, kr in {"Malika": "말리카", "Aziz": "아지즈", "Dilnoza": "딜노자", "Jasur": "자수르", "Islom": "이슬롬",
                        "Muhammad": "무함마드", "Otabek": "오타벡", "Kamola": "카몰라", "Шахзод": "샤흐조드"}.items():
            self.assertEqual(hangul.to_hangul(lat), kr, lat)

    def test_extract(self):
        self.assertEqual(hangul.extract_names("Ismim Malika 😍"), ["Malika"])
        self.assertEqual(hangul.extract_names("Malika va Aziz"), ["Malika", "Aziz"])
        self.assertEqual(hangul.extract_names("Zo'r video!"), [])
        self.assertEqual(hangul.extract_names("Juda zo'r ekan bu ilova menga yoqdi"), [])

    def test_reply_has_no_links(self):
        r = hangul.reply_for("Sardor")
        self.assertTrue(r.startswith("Sardor → 사르도르"))
        self.assertFalse(brain.LINKS.search(r))


class HangulFlowTest(FlowTest):
    def _comment(self, key, text, caption=CAPTION):
        m = tg_msg(key, text)
        m.update(context=caption, ref={"kind": "comment", "id": key})
        return m

    def test_name_comment_answered_even_when_models_down(self):
        FakeTG.inbox = [self._comment("ig:c:1", "Islom"), self._comment("ig:c:2", "Zo'r!")]
        with mock.patch.object(brain, "decide", side_effect=RuntimeError("down")):
            main.run()
        self.assertEqual(self.replies().get("ig:c:1", "").split("\n")[0], "Islom → 이슬롬")
        self.assertNotIn("ig:c:2", self.replies())

    def test_other_posts_unchanged(self):
        FakeTG.inbox = [self._comment("ig:c:3", "Islom", caption="Boshqa post")]
        with mock.patch.object(brain, "decide", side_effect=RuntimeError("down")):
            main.run()
        self.assertEqual(self.replies(), {})


if __name__ == "__main__":
    unittest.main()
