"""gotopic.uz reellari statistikasi (faqat o'qiydi): ko'rish, like, saqlash, ulashish, obuna — eng yaxshisi tepada."""
import json, os, sys, requests
API = "https://graph.instagram.com/v23.0"
H = {"Authorization": f"Bearer {os.environ['IG_TOKEN_GOTOPIC'].strip()}"}
def g(path, **p):
    r = requests.get(f"{API}/{path}", headers=H, params=p, timeout=40)
    return r.json()
print("ACC", json.dumps(g("me", fields="username,followers_count,media_count"), ensure_ascii=False))
media, url, params = [], "me/media", {"fields": "id,caption,timestamp,media_product_type,permalink,like_count,comments_count", "limit": 50}
while url and len(media) < 120:
    d = g(url, **params); media += d.get("data", [])
    nxt = (d.get("paging") or {}).get("cursors", {}).get("after") if (d.get("paging") or {}).get("next") else None
    params = {**params, "after": nxt} if nxt else None; url = url if nxt else None
rows = []
for m in media:
    ins = g(f"{m['id']}/insights", metric="views,reach,saved,shares,total_interactions,follows,ig_reels_avg_watch_time")
    if "error" in ins:
        ins = g(f"{m['id']}/insights", metric="views,reach,saved,shares,total_interactions")
    v = {x["name"]: (x.get("values") or [{}])[0].get("value", x.get("total_value", {}).get("value")) for x in ins.get("data", [])}
    rows.append({"t": m["timestamp"][:16], "url": m.get("permalink"), "views": v.get("views") or 0, "reach": v.get("reach"),
                 "likes": m.get("like_count"), "com": m.get("comments_count"), "saved": v.get("saved"), "shares": v.get("shares"),
                 "follows": v.get("follows"), "watch_ms": v.get("ig_reels_avg_watch_time"),
                 "cap": (m.get("caption") or "").replace("\n", " ")[:140], "err": (ins.get("error") or {}).get("message", "")[:80]})
rows.sort(key=lambda r: r["views"] or 0, reverse=True)
for r in rows:
    print("ROW", json.dumps(r, ensure_ascii=False))
