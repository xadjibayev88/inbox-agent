import unittest

from inbox import igapi


class IgApiTest(unittest.TestCase):
    def test_instagram_login_token_keeps_graph_instagram(self):
        self.assertEqual(igapi.url("IGAAxyz", "IG_TOKEN_GOTOPIC", "me/media"), "https://graph.instagram.com/v23.0/me/media")

    def test_facebook_token_uses_graph_facebook_and_ig_id(self):
        self.assertEqual(igapi.url("EAAxyz", "IG_TOKEN_GOTOPIC", "me/media"),
                         "https://graph.facebook.com/v23.0/17841419006585049/media")
        self.assertEqual(igapi.url("EAAxyz", "IG_TOKEN_GOTOPIC", "me"), "https://graph.facebook.com/v23.0/17841419006585049")
        self.assertEqual(igapi.url("EAAxyz", "", "123/comments"), "https://graph.facebook.com/v23.0/123/comments")

    def test_facebook_token_without_id_fails_clearly(self):
        with self.assertRaises(RuntimeError):
            igapi.url("EAAxyz", "IG_TOKEN_NOPE", "me/media")

    def test_user_id_field_mapped(self):
        self.assertEqual(igapi.fields("EAA1", "me", {"fields": "user_id,username"}), {"fields": "id,username"})
        self.assertEqual(igapi.fields("IGAA1", "me", {"fields": "user_id,username"}), {"fields": "user_id,username"})


if __name__ == "__main__":
    unittest.main()
