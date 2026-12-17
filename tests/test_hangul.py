"""Ism → Hangul: «Ismingizni izohga yozing» postidagi izohlarga javob (egasi buyrug'i 2026-12-03)."""
import unittest
from unittest import mock

from inbox import brain, fast, hangul, main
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


class QuizTest(unittest.TestCase):
    CAP = "Koreyscha bilmasangiz ham o'qiysiz! Oxirgisini o'zingiz o'qing 👇"

    def test_quiz(self):
        self.assertTrue(hangul.fast_reply(self.CAP, "Muzqaymoq!").startswith("To'g'ri"))
        self.assertTrue(hangul.fast_reply(self.CAP, "ice cream 🍦").startswith("To'g'ri"))
        self.assertTrue(hangul.fast_reply(self.CAP, "pitsa").startswith("Yaqin"))
        self.assertEqual(hangul.fast_reply(self.CAP, "Bu ilova juda zo'r ekan, qayerdan yuklasa bo'ladi?"), "")
        self.assertEqual(hangul.fast_reply("Oddiy post", "Islom"), "")
        self.assertTrue(hangul.fast_reply(CAPTION, "Islom").startswith("Islom → 이슬롬"))


class FakeIG:
    def __init__(self, comments):
        self.acc, self.sent, self.comments = {"name": "gotopic.uz"}, [], comments

    def _req(self, method, path, **kw):
        if path == "me":
            return {"username": "gotopic.uz"}
        if path == "me/media":
            return {"data": [{"id": "m1", "caption": CAPTION}, {"id": "m2", "caption": "Boshqa post"}]}
        return {"data": self.comments if path == "m1/comments" else [{"id": "x", "text": "Islom", "username": "a"}]}

    def _pages(self, path, params, cap):
        return self._req("GET", path, params=params).get("data", [])[:cap]

    def reply(self, msg, text):
        self.sent.append((msg["ref"]["id"], text))


class FastTest(unittest.TestCase):
    @mock.patch.object(fast, "MAX_PER_RUN", 40)
    def test_replies_once_and_limits_author(self):
        mine = {"data": [{"username": "gotopic.uz"}]}
        ig = FakeIG([
            {"id": "1", "text": "Islom", "username": "a"},
            {"id": "2", "text": "Malika", "username": "b", "replies": mine},      # allaqachon javob berilgan
            {"id": "3", "text": "Zo'r!", "username": "c"},                         # ism emas
            {"id": "4", "text": "Aziz", "username": "gotopic.uz"},                 # o'zimiz
        ] + [{"id": f"s{i}", "text": "Jasur", "username": "spam"} for i in range(6)])
        n = fast.run_account(ig)
        ids = [i for i, _ in ig.sent]
        self.assertEqual(ids[:1], ["1"])
        self.assertNotIn("2", ids)
        self.assertNotIn("3", ids)
        self.assertNotIn("x", ids)        # boshqa post
        self.assertEqual(sum(1 for i in ids if i.startswith("s")), fast.MAX_PER_AUTHOR)
        self.assertEqual(n, len(ids))


class HangulFlowTest(FlowTest):
    def test_main_leaves_name_comments_to_fast(self):
        m = tg_msg("ig:c:1", "Islom")
        m.update(context=CAPTION, ref={"kind": "comment", "id": "ig:c:1"})
        FakeTG.inbox = [m]
        with mock.patch.object(brain, "decide", side_effect=AssertionError("model chaqirilmasin")):
            main.run()
        self.assertEqual(self.replies(), {})


if __name__ == "__main__":
    unittest.main()


def test_kname_reply_latin_and_hangul():
    import random
    from inbox import hangul
    cap = "Koreyada tug'ilganingizda ismingiz nima bo'lardi? 🇰🇷"
    assert hangul.is_kname_post(cap) and hangul.fast_post(cap)
    r = random.Random(1)
    assert hangul.kname_reply("Pak che jun", r).startswith("Pak Chejun → 박채준")
    assert hangul.kname_reply("Im Do Yun", r).startswith("Im Doyun → 임도윤")
    assert hangul.kname_reply("Li hyon jun😂", r).startswith("Li Hyonjun → 이현준")
    assert hangul.kname_reply("Kim Seo-yeon", r).startswith("Kim Soyon → 김서연")
    assert hangul.kname_reply("박소호👽", r) == ""          # 소 jadvalda yo'q — model javob beradi
    assert hangul.kname_reply("정지호", r).startswith("정지호 — Jong Jixo")
    assert hangul.kname_reply("Lileyun", r) == ""
    assert hangul.kname_reply("Zo'r video!", r) == ""
    assert hangul.fast_reply(cap, "Pak che jun").startswith("Pak Chejun")
