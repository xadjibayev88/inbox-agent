"""Instagram izohlar API diagnostikasi (faqat o'qiydi): har akkaunt tokeni izohlarni ko'ra oladimi."""
import os, sys, requests
sys.path.insert(0, ".")
from inbox import igapi
API = "https://graph.instagram.com/v23.0"
for env in ("IG_TOKEN_GOTOPIC", "IG_TOKEN_VOILA", "IG_TOKEN_APEXWEALTHS", "IG_TOKEN_H6YOTIY", "IG_TOKEN_APEXTRADER", "IG_TOKEN_SAFAR"):
    tok = os.environ.get(env, "").strip()
    if not tok:
        print(env, "token yo'q"); continue
    H = {"Authorization": f"Bearer {tok}"}
    g = lambda p, **q: requests.get(igapi.url(tok, env, p), headers=H, params=igapi.fields(tok, p, q), timeout=30).json()
    me = g("me", fields="user_id,username,account_type")
    dbg = "FB token" if igapi.is_fb(tok) else "IG token"
    ms = g("me/media", fields="id,comments_count", limit=25).get("data", [])
    withc = [m for m in ms if m.get("comments_count")]
    seen = sum(len(g(f"{m['id']}/comments", fields="id").get("data", [])) for m in withc[:6])
    print(env, me.get("username"), "IGID", me.get("user_id"), "| izoh soni (count):", sum(m["comments_count"] for m in withc[:6]), "| API ko'rsatgani:", seen, "|", dbg, me.get("error", ""))
