"""Rejalashtirilgan kanal postlari (TELEGRAM_POST repo o'rnini bosadi).

Egasi botga yozadi:
  /post 2026-11-30 18:00 matn   — shu vaqtda (Toshkent) kanalga yuboriladi
  /post 18:00 matn              — bugun shu vaqtda (o'tib ketgan bo'lsa ertaga)
  /post hozir matn              — keyingi ishga tushishda darhol
  /postlar                      — navbatdagi postlar
  /postochir 3                  — 3-postni bekor qilish
Rasmli post: rasm yuborib, izohiga (caption) /post ... yozing.
Postlar shifrlangan holatda (state["posts"]) saqlanadi.
"""
from __future__ import annotations

import logging
import os
import re
from datetime import datetime, timedelta, timezone

import requests

from . import store

log = logging.getLogger("inbox")
TZ = timezone(timedelta(hours=5))  # Toshkent
MAX_LATE = timedelta(hours=24)
# Yuborilishi kerak bo'lmagan andoza matnlar (2026-11-05 da shunday matn kanalga ketib qolgan)
PLACEHOLDER = re.compile(r"bu yerga|shu yerga .* yozing|\btodo\b|\[matn\]|lorem ipsum", re.I)

USAGE = ("Yozilishi:\n/post 2026-11-30 18:00 matn\n/post 18:00 matn (bugun yoki ertaga)\n/post hozir matn\n"
         "Rasm bilan: rasm yuborib, izohiga /post ... yozing.\n/postlar — navbat\n/postochir <raqam> — bekor qilish")


def parse(text: str, now: datetime | None = None) -> tuple[datetime, str]:
    """'/post ...' buyrug'idan (UTC vaqt, matn). Xato bo'lsa ValueError (o'zbekcha izoh bilan)."""
    now = (now or store.now()).astimezone(TZ)
    body = text.strip()[len("/post"):].strip()
    m = re.match(r"(\d{4}-\d{2}-\d{2})\s+(\d{1,2}:\d{2})\s+(.+)", body, re.S)
    if m:
        when = datetime.strptime(f"{m.group(1)} {m.group(2)}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
        rest = m.group(3)
    elif (m := re.match(r"(\d{1,2}:\d{2})\s+(.+)", body, re.S)):
        h, mi = map(int, m.group(1).split(":"))
        when = now.replace(hour=h, minute=mi, second=0, microsecond=0)
        if when <= now:
            when += timedelta(days=1)
        rest = m.group(2)
    elif (m := re.match(r"hozir\s+(.+)", body, re.S | re.I)):
        when, rest = now, m.group(1)
    else:
        raise ValueError("Vaqt topilmadi.\n" + USAGE)
    rest = rest.strip()
    if not rest:
        raise ValueError("Post matni bo'sh.")
    if PLACEHOLDER.search(rest):
        raise ValueError("Matnda andoza so'zlar bor (masalan 'Bu yerga ... yozing'). Haqiqiy matnni yozing.")
    if when < now - timedelta(minutes=5):
        raise ValueError("Bu vaqt o'tib ketgan.")
    return when.astimezone(timezone.utc), rest


def add(state: dict, when: datetime, text: str, photo: str | None = None) -> dict:
    posts = state.setdefault("posts", [])
    pid = max((p["id"] for p in posts), default=0) + 1
    post = {"id": pid, "at": store.iso(when), "text": text, "status": "pending"}
    if photo:
        post["photo"] = photo
    posts.append(post)
    return post


def local(ts: str) -> str:
    return store.parse(ts).astimezone(TZ).strftime("%Y-%m-%d %H:%M")


def listing(state: dict) -> str:
    pend = [p for p in state.get("posts", []) if p["status"] == "pending"]
    if not pend:
        return "Navbatda post yo'q."
    return "Navbatdagi postlar:\n" + "\n".join(
        f"{p['id']}. {local(p['at'])}{' 🖼' if p.get('photo') else ''} — {p['text'][:80]}" for p in pend)


def cancel(state: dict, pid: int) -> bool:
    for p in state.get("posts", []):
        if p["id"] == pid and p["status"] == "pending":
            p["status"] = "cancelled"
            return True
    return False


class Channel:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.token = (os.environ.get(cfg.get("token_env", ""), "").strip()
                      or os.environ.get(cfg.get("fallback_token_env", ""), "").strip())
        self.chat = os.environ.get(cfg.get("chat_env", ""), "").strip()

    @property
    def enabled(self) -> bool:
        return bool(self.token and self.chat)

    def _call(self, method: str, **params):
        r = requests.post(f"https://api.telegram.org/bot{self.token}/{method}", json=params, timeout=40)
        data = r.json()
        if not data.get("ok"):
            raise RuntimeError(f"Telegram {method}: {data.get('description')}")
        return data["result"]

    def send(self, post: dict) -> None:
        text = post["text"].strip()
        if self.cfg.get("disclaimer"):
            text += "\n\n" + self.cfg["disclaimer"]
        chat = int(self.chat) if self.chat.lstrip("-").isdigit() else self.chat
        if post.get("photo") and len(text) <= 1024:
            self._call("sendPhoto", chat_id=chat, photo=post["photo"], caption=text)
        elif post.get("photo"):
            self._call("sendPhoto", chat_id=chat, photo=post["photo"])
            self._call("sendMessage", chat_id=chat, text=text)
        else:
            self._call("sendMessage", chat_id=chat, text=text)


def send_due(state: dict, channel: Channel) -> list[str]:
    """Vaqti kelgan postlarni yuboradi; egasiga yuboriladigan xabarlar ro'yxatini qaytaradi."""
    notes = []
    now = store.now()
    for p in state.get("posts", []):
        if p["status"] != "pending" or store.parse(p["at"]) > now:
            continue
        if now - store.parse(p["at"]) > MAX_LATE:
            p["status"] = "skipped"
            notes.append(f"Post {p['id']} 24 soatdan ko'p kechikdi, yuborilmadi: {p['text'][:60]}")
            continue
        if not channel.enabled:
            notes.append("Post vaqti keldi, lekin POST_CHAT_ID sozlanmagan (README).")
            break
        try:
            channel.send(p)
            p["status"], p["sent_at"] = "sent", store.iso()
            notes.append(f"Post {p['id']} kanalga yuborildi.")
        except Exception as e:  # noqa: BLE001 — keyingi ishga tushishda qayta uriniladi
            p["tries"] = p.get("tries", 0) + 1
            notes.append(f"Post {p['id']} yuborilmadi: {e}"[:300])
            if p["tries"] >= 5:
                p["status"] = "failed"
    # 60 kundan eski yuborilgan/bekor qilinganlarni tozalash
    cut = now - timedelta(days=60)
    state["posts"] = [p for p in state.get("posts", [])
                      if p["status"] == "pending" or store.parse(p["at"]) >= cut]
    return notes
