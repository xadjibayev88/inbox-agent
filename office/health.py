"""🛠 Texnik nazoratchi: egasining barcha repolaridagi avtomatlar holatini tekshiradi.

python3 office/health.py            → markdown hisobot (stdout)
python3 office/health.py --issues   → faqat muammolar (bo'sh bo'lsa hech narsa chiqmaydi)

Public repolar GitHub API orqali tokensiz o'qiladi. GITHUB_TOKEN bo'lsa so'rov limiti kattaroq.
Har avtomat uchun: oxirgi ishga tushish, oxirgi 24 soatdagi xatolar, jadvaldagi workflow uzoq vaqt
ishlamay qolganmi (masalan bepul daqiqalar tugagani yoki kalit yaroqsizligi).
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import requests

OWNER = "xadjibayev88"
# repo -> (izoh, nechta soat ichida kamida bitta muvaffaqiyatli ishga tushish kutiladi; None = tekshirilmaydi)
REPOS = {
    "shorts-agent": ("Bilarmidingiz + apex_wealths YouTube/Instagram", {"YouTube Shorts Agent": 26, "apex_wealths (YouTube + Instagram)": 26,
                                                                        "Kanal statistikasi (kunlik)": 30}),
    "status-agent": ("@h6yotiy Instagram iqtiboslari", {"Status joylash": 6}),
    "Apex_Agent_Gemini": ("ApexTrader Telegram + Instagram", {"Signal va chorlov Reels (Instagram)": 30, "Forex maktabi (kunlik dars + viktorina)": 30,
                                                              "Post to Telegram": None}),
    "inbox-agent": ("Inbox + video ofisi", {"Inbox (xabarlar)": 2, "Kunlik xulosa": 30}),
    "Xm-Forex": ("XM Forex Telegram bot", {"Telegram bot (buyruqlar, har soat)": 3,
                                           # 2026-11-10 dan ataylab to'xtatilgan (ishi Apex_Agent_Gemini'ga ko'chgan)
                                           "Kunlik Reels (video yaratish va joylash)": None, "Telegram kunlik post": None}),
    "status-videos": ("AI ofis (eski)", {}),
    "multfilm-studio": ("Multfilm ovozlari", {}),
}
API = "https://api.github.com"


def _get(path: str, **params):
    hdr = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        hdr["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    r = requests.get(f"{API}{path}", headers=hdr, params=params, timeout=30)
    r.raise_for_status()
    return r.json()


def _ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def check() -> tuple[list[str], list[str]]:
    now = datetime.now(timezone.utc)
    lines, issues = [], []
    for repo, (desc, expect) in REPOS.items():
        try:
            runs = _get(f"/repos/{OWNER}/{repo}/actions/runs", per_page=100).get("workflow_runs", [])
        except requests.RequestException as e:
            issues.append(f"{repo}: tekshirib bo'lmadi ({e.__class__.__name__})")
            continue
        by: dict[str, list] = {}
        for r in runs:
            by.setdefault(r["name"], []).append(r)
        lines.append(f"\n**{repo}** — {desc}")
        for name, rs in by.items():
            last = rs[0]
            day = [r for r in rs if now - _ts(r["created_at"]) < timedelta(hours=24)]
            fails = [r for r in day if r["conclusion"] == "failure"]
            ok = [r for r in rs if r["conclusion"] == "success"]
            mark = "✅" if last["conclusion"] == "success" else ("⏳" if last["status"] != "completed" else "❌")
            lines.append(f"- {mark} {name}: oxirgi {last['created_at'][:16].replace('T', ' ')} UTC, "
                         f"24 soatda {len(day)} ta ({len(fails)} xato)")
            if last["conclusion"] == "failure" and fails and len(fails) >= max(2, len(day) // 2):
                issues.append(f"{repo} / {name}: 24 soatda {len(fails)}/{len(day)} marta yiqildi — {fails[0]['html_url']}")
        for name, hours in expect.items():
            if hours is None:
                continue
            ok = [r for r in by.get(name, []) if r["conclusion"] == "success"]
            if not ok:
                issues.append(f"{repo} / {name}: hech qachon muvaffaqiyatli ishlamagan")
            elif now - _ts(ok[0]["created_at"]) > timedelta(hours=hours):
                age = int((now - _ts(ok[0]["created_at"])).total_seconds() // 3600)
                issues.append(f"{repo} / {name}: {age} soatdan beri muvaffaqiyatli ishlamadi (kutilgan: har {hours} soatda)")
    return lines, issues


def main() -> int:
    lines, issues = check()
    if "--issues" in sys.argv:
        print("\n".join(f"- {i}" for i in issues))
        return 0
    head = "## 🛠 Avtomatlar holati\n" + ("\n**Muammolar:**\n" + "\n".join(f"- {i}" for i in issues) if issues else "\nMuammo yo'q.")
    print(head + "\n" + "\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
