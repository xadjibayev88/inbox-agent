"""Yurak urishi: kechikkan avtomatlarni ishga tushiradi (GitHub jadvallari ishonchsiz bo'lgani uchun).

python3 office/heartbeat.py   (GH_TOKEN — inbox-agent uchun, REPOS_PAT — boshqa repolar uchun)
Qoidalar: (repo, workflow fayli, maks yoshi daqiqada, UTC soat oralig'i yoki None, ref)
"""
import os
import sys
from datetime import datetime, timezone

import requests

OWNER = "xadjibayev88"
RULES = [
    ("inbox-agent", "inbox.yml", 40, None, "ccr-fc013c7c-skmvcg"),
    ("inbox-agent", "office.yml", "daily@02:15", None, "ccr-fc013c7c-skmvcg"),
    ("inbox-agent", "research.yml", 26 * 60, None, "ccr-fc013c7c-skmvcg"),
    ("inbox-agent", "studio.yml", 26 * 60, (3, 17), "ccr-fc013c7c-skmvcg"),
    ("Apex_Agent_Gemini", "main.yml", 3 * 60, (4, 16), "main"),
    ("Xm-Forex", "telegram-bot.yml", 2 * 60, None, "main"),
]


def api(method, path, token, **kw):
    r = requests.request(method, f"https://api.github.com{path}", timeout=30, **kw,
                         headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    return r


def main() -> int:
    now = datetime.now(timezone.utc)
    own, pat = os.environ.get("GH_TOKEN", ""), os.environ.get("REPOS_PAT", "")
    out = []
    for repo, wf, age, hours, ref in RULES:
        token = own if repo == "inbox-agent" else pat
        if not token:
            out.append(f"{repo}/{wf}: token yo'q"); continue
        r = api("GET", f"/repos/{OWNER}/{repo}/actions/workflows/{wf}/runs?per_page=1", token)
        runs = r.json().get("workflow_runs", []) if r.ok else []
        last = runs[0] if runs else None
        if last and last["status"] in ("queued", "in_progress", "waiting", "pending"):
            out.append(f"{repo}/{wf}: ishlayapti"); continue
        if hours and not (hours[0] <= now.hour < hours[1]):
            out.append(f"{repo}/{wf}: vaqti emas"); continue
        started = datetime.fromisoformat(last["created_at"].replace("Z", "+00:00")) if last else None
        if age == "daily@02:15":
            today = now.replace(hour=1, minute=30, second=0, microsecond=0)
            due = (now.hour, now.minute) >= (2, 15) and (not started or started < today)
        else:
            due = not started or (now - started).total_seconds() / 60 > age
        if not due:
            out.append(f"{repo}/{wf}: joyida"); continue
        d = api("POST", f"/repos/{OWNER}/{repo}/actions/workflows/{wf}/dispatches", token, json={"ref": ref})
        out.append(f"{repo}/{wf}: {'ISHGA TUSHIRILDI' if d.status_code == 204 else f'xato {d.status_code}'}")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
