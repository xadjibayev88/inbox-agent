"""Instagram izohlar API diagnostikasi (faqat o'qiydi): har akkaunt tokeni izohlarni ko'ra oladimi."""
import os, requests
API = "https://graph.instagram.com/v23.0"
for env in ("IG_TOKEN_GOTOPIC", "IG_TOKEN_VOILA", "IG_TOKEN_APEXWEALTHS", "IG_TOKEN_H6YOTIY", "IG_TOKEN_APEXTRADER"):
    tok = os.environ.get(env, "").strip()
    if not tok:
        print(env, "token yo'q"); continue
    H = {"Authorization": f"Bearer {tok}"}
    g = lambda p, **q: requests.get(f"{API}/{p}", headers=H, params=q, timeout=30).json()
    me = g("me", fields="username,account_type")
    dbg = requests.get("https://graph.instagram.com/debug_token", params={"input_token": tok, "access_token": tok}, timeout=30).text[:200]
    ms = g("me/media", fields="id,comments_count", limit=25).get("data", [])
    withc = [m for m in ms if m.get("comments_count")]
    seen = sum(len(g(f"{m['id']}/comments", fields="id").get("data", [])) for m in withc[:6])
    print(env, me.get("username"), "| izoh soni (count):", sum(m["comments_count"] for m in withc[:6]), "| API ko'rsatgani:", seen, "| app:", g("me", fields="id").get("id"), dbg[:120])
