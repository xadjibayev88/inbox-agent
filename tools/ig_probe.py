"""Instagram izohlar API diagnostikasi (faqat o'qiydi): nega /comments bo'sh qaytadi."""
import json, os, requests
API = "https://graph.instagram.com/v23.0"
tok = os.environ["IG_TOKEN_GOTOPIC"].strip()
H = {"Authorization": f"Bearer {tok}"}
def g(path, **p):
    r = requests.get(f"{API}/{path}", headers=H, params=p, timeout=30)
    return r.status_code, r.text[:500]
print("me", g("me", fields="user_id,username,account_type"))
for mid in ("18100200968129916", "18156400897545034"):
    print(mid, "media", g(mid, fields="id,comments_count,like_count,media_product_type,timestamp,permalink"))
    print(mid, "c1", g(f"{mid}/comments", fields="id,text,username,timestamp"))
    print(mid, "c2", g(f"{mid}/comments"))
    print(mid, "c3", g(mid, fields="comments{id,text,username}"))
r = requests.get("https://graph.instagram.com/me/permissions", headers=H, timeout=30)
print("perms", r.status_code, r.text[:300])
