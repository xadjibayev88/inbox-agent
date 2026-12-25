"""Ofis workflow'i uchun yordamchi buyruqlar (office.yml chaqiradi).

python3 office/tools.py matrix                  — plan.json dagi topshiriqlar ID'lari (JSON)
python3 office/tools.py job <id>                — office/jobs/<id>/job.json ni rejadan yozadi
python3 office/tools.py check-plan              — plan.json to'g'riligini tekshiradi
python3 office/tools.py say <rol> <fayl|matn>   — egasiga Telegram hisobot (rol belgisi bilan)
python3 office/tools.py video <fayl> <izoh>     — egasiga videoni yuboradi (oldindan ko'rish)
python3 office/tools.py ready <id> <url> [zaxira_url] — office/ready/<id>.json (3-menejer navbati)
python3 office/tools.py when <id>               — tavsiya qilingan joylash vaqti
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OFFICE = ROOT / "office"
TZ = timezone(timedelta(hours=5))
ROLES = {"boshliq": "👔 Boshliq", "kontent": "✍️ 1-menejer (kontent)", "video": "🎬 2-menejer (video)",
         "nashr": "📤 3-menejer (nashr va tahlil)", "ofis": "🏢 Ofis", "tadqiqot": "🔎 Tadqiqot bo'limi",
         "tuzatuvchi": "🔧 Tuzatuvchi"}
APPS = {"voila", "gotopic", "safar"}
PLATFORMS = {"instagram", "youtube", "telegram"}


def plan() -> dict:
    return json.loads((OFFICE / "plan.json").read_text(encoding="utf-8"))


def job_of(jid: str) -> dict:
    jf = OFFICE / "jobs" / jid / "job.json"
    if jf.exists():  # studiya joblari rejada yo'q — o'z job.json idan
        return json.loads(jf.read_text(encoding="utf-8"))
    for j in plan()["jobs"]:
        if j["id"] == jid:
            return j
    raise SystemExit(f"Rejada {jid} yo'q")


def check_plan() -> None:
    p = plan()
    jobs = p.get("jobs")
    if not isinstance(jobs, list) or not jobs:
        raise SystemExit("plan.json: jobs bo'sh")
    if len(jobs) > 6:  # egasi 2026-12-02: Go Topic 3 + Voilà 2; 2026-12-16: + Safar 1
        raise SystemExit("plan.json: kuniga 6 tadan ortiq video emas")
    seen = set()
    for j in jobs:
        for k in ("id", "app", "idea", "publish_at", "duration"):
            if k not in j:
                raise SystemExit(f"plan.json: {j.get('id')} da {k} yo'q")
        if j["app"] not in APPS or j["id"] in seen or not j["id"].replace("-", "").isalnum():
            raise SystemExit(f"plan.json: {j['id']} noto'g'ri")
        if not 10 <= float(j["duration"]) <= 45:
            raise SystemExit(f"plan.json: {j['id']} uzunligi 10–45 s bo'lishi kerak")
        try:
            datetime.strptime(j["publish_at"], "%Y-%m-%d %H:%M")
        except ValueError:
            raise SystemExit(f"plan.json: {j['id']} vaqti 'YYYY-MM-DD HH:MM' shaklida emas") from None
        if not set(j.get("platforms", PLATFORMS)) <= PLATFORMS:
            raise SystemExit(f"plan.json: {j['id']} platformasi noto'g'ri")
        seen.add(j["id"])
    print(f"Reja to'g'ri: {len(jobs)} ta video")


def _tg(method: str, **kw):
    token, owner = os.environ.get("INBOX_BOT_TOKEN", ""), os.environ.get("TELEGRAM_OWNER_ID", "")
    if not (token and owner):
        print("Telegram kaliti yo'q — hisobot yuborilmadi", file=sys.stderr)
        return
    data, files = {"chat_id": owner, **kw.pop("data", {})}, kw.pop("files", None)
    # Katta video sekin yuklanadi: hisobot yuborilmasa ham navbatga qo'yish ishi yiqilmasin (2026-12-25 dagi uzilish).
    for n in range(3):
        for f in (files or {}).values():
            f.seek(0)
        try:
            r = requests.post(f"https://api.telegram.org/bot{token}/{method}", timeout=(20, 300), data=data, files=files).json()
        except (requests.RequestException, ValueError) as e:
            print(f"::warning::Telegram {method}: {type(e).__name__}, urinish {n + 1}/3")
            time.sleep(5 * (n + 1))
            continue
        if not r.get("ok"):
            print(f"Telegram: {r.get('description')}", file=sys.stderr)
        return


def say(role: str, src: str) -> None:
    try:
        p = Path(src)
        text = p.read_text(encoding="utf-8").strip() if p.is_file() else src
    except OSError:  # matn juda uzun — fayl nomi emas
        text = src
    text = f"{ROLES.get(role, role)}\n\n{text}" if text else f"{ROLES.get(role, role)}: hisobot bo'sh"
    try:
        for i in range(0, len(text), 3900):
            _tg("sendMessage", data={"text": text[i:i + 3900]})
    except RuntimeError as e:  # bot tokeni ishlamasa workflow yiqilmasin
        print(f"::warning::Telegram xabari yuborilmadi: {e}")


def video(path: str, caption: str) -> None:
    with open(path, "rb") as f:
        _tg("sendVideo", data={"caption": caption[:1024], "supports_streaming": "true"}, files={"video": f})


def ready(jid: str, url: str, url_alt: str = "") -> None:
    j = job_of(jid)
    d = OFFICE / "jobs" / jid
    try:
        local = datetime.strptime(str(j.get("publish_at", ""))[:16], "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
    except ValueError:  # noto'g'ri shakl — eng yaqin 20:00 (Toshkent)
        now = datetime.now(TZ)
        local = now.replace(hour=20, minute=0, second=0, microsecond=0)
        if local <= now:
            local += timedelta(days=1)
    item = {"id": jid, "app": j["app"], "idea": j["idea"], "url": url, "url_alt": url_alt,
            "caption": (d / "caption.txt").read_text(encoding="utf-8").strip() if (d / "caption.txt").exists() else "",
            "title": (d / "title.txt").read_text(encoding="utf-8").strip() if (d / "title.txt").exists() else j["idea"],
            "publish_at": local.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "platforms": j.get("platforms", sorted(PLATFORMS)), "source": j.get("source", "")}
    if (d / "kino.json").exists():
        item["thumb"] = 1600  # 3D studiya: 1,6-soniyada ilmoq to'liq ko'rinadi — Instagram sahifasidagi muqova shu kadr
    (OFFICE / "ready").mkdir(exist_ok=True)
    (OFFICE / "ready" / f"{jid}.json").write_text(json.dumps(item, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Navbatga qo'yildi: {jid} → {j['publish_at']} (Toshkent)")


def main() -> None:
    cmd, *a = sys.argv[1:]
    if cmd == "matrix":
        # Egasi 2026-11-29: o'z limiti — kuniga 1 ta video (MAX_VIDEOS bilan o'zgartiriladi)
        print(json.dumps([j["id"] for j in plan()["jobs"]][:int(os.environ.get("MAX_VIDEOS", "1"))]))
    elif cmd == "job":
        d = OFFICE / "jobs" / a[0]
        d.mkdir(parents=True, exist_ok=True)
        (d / "job.json").write_text(json.dumps(job_of(a[0]), ensure_ascii=False, indent=1), encoding="utf-8")
    elif cmd == "check-plan":
        check_plan()
    elif cmd == "say":
        say(a[0], a[1])
    elif cmd == "video":
        video(a[0], a[1])
    elif cmd == "when":
        print(job_of(a[0]).get("publish_at", "—"))
    elif cmd == "ready":
        ready(*a[:3])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
