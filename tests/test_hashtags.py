from inbox.publish import cap_hashtags


def test_keeps_first_five_hashtags_and_text():
    cap = "Salom 👋\n\nFoydali bo'lsa, saqlab qo'ying 🔖\n\n#a #b #c #d #e #f #g"
    out = cap_hashtags(cap)
    assert out.startswith("Salom 👋\n\nFoydali bo'lsa, saqlab qo'ying 🔖")
    assert out.endswith("#a #b #c #d #e")
    assert "#f" not in out and "#g" not in out


def test_leaves_short_lists_and_non_tags_alone():
    cap = "3 ta tag: #koreystili #topik #gotopic"
    assert cap_hashtags(cap) == cap
    assert cap_hashtags("Hech qanday tag yo'q") == "Hech qanday tag yo'q"
