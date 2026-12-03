"""gotopic.uz reellari statistikasi (faqat o'qiydi): ko'rish, like, saqlash, ulashish, obuna, izohlar — eng yaxshisi tepada.

Instagram va Facebook (System user) tokeni bilan ishlaydi (inbox/igapi.py).
"""
import json
import os
import sys

import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from inbox import igapi  # noqa: E402

ENV = "IG_TOKEN_GOTOPIC"
TOKEN = os.environ[ENV].strip()
H = {"Authorization": f"Bearer {TOKEN}"}


def g(path, **p):
    r = requests.get(igapi.url(TOKEN, ENV, path), headers=H, params=igapi.fields(TOKEN, path, p), timeout=40)
    return r.json()


print("ACC", json.dumps(g("me", fields="username,followers_count,media_count"), ensure_ascii=False))
media, path, params = [], "me/media", {"fields": "id,caption,timestamp,media_product_type,permalink,like_count,comments_count", "limit": 50}
while path and len(media) < 120:
    d = g(path, **params)
    if "error" in d:
        print("ERR media", d["error"].get("message"))
        break
    media += d.get("data", [])
    nxt = (d.get("paging") or {}).get("cursors", {}).get("after") if (d.get("paging") or {}).get("next") else None
    params = {**params, "after": nxt} if nxt else None
    path = path if nxt else None
rows = []
for m in media:
    ins = g(f"{m['id']}/insights", metric="views,reach,saved,shares,total_interactions,follows,ig_reels_avg_watch_time")
    if "error" in ins:
        ins = g(f"{m['id']}/insights", metric="views,reach,saved,shares,total_interactions")
    v = {x["name"]: (x.get("values") or [{}])[0].get("value", x.get("total_value", {}).get("value")) for x in ins.get("data", [])}
    rows.append({"id": m["id"], "t": m["timestamp"][:16], "url": m.get("permalink"), "views": v.get("views") or 0, "reach": v.get("reach"),
                 "likes": m.get("like_count"), "com": m.get("comments_count"), "saved": v.get("saved"), "shares": v.get("shares"),
                 "follows": v.get("follows"), "watch_ms": v.get("ig_reels_avg_watch_time"),
                 "cap": (m.get("caption") or "").replace("\n", " ")[:300], "err": (ins.get("error") or {}).get("message", "")[:80]})
rows.sort(key=lambda r: r["views"] or 0, reverse=True)
for r in rows:
    print("ROW", json.dumps(r, ensure_ascii=False))
# Eng ko'p izoh yig'gan reellardagi izohlar (odamlar nima yozayotgani) — faqat matn, foydalanuvchi nomlarisiz.
for r in sorted(rows, key=lambda r: r["com"] or 0, reverse=True)[:8]:
    cs = g(f"{r['id']}/comments", fields="text", limit=50).get("data", [])
    print("COM", r["id"], json.dumps([c.get("text", "")[:80] for c in cs], ensure_ascii=False))
