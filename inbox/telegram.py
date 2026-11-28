"""Telegram: botga kelgan shaxsiy xabarlar, guruh va kanal izohlari (discussion group).

Bot getUpdates orqali o'qiydi, shuning uchun shu token boshqa joyda webhook yoki polling
uchun ishlatilmasligi kerak. Inbox uchun alohida bot oching (README).
"""
from __future__ import annotations

import logging
import os

import requests

log = logging.getLogger("inbox")
API = "https://api.telegram.org/bot{token}/{method}"


class Telegram:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.token = os.environ.get(cfg["token_env"], "").strip()
        owner = os.environ.get(cfg["owner_env"], "").strip()
        self.owner_id = int(owner) if owner.lstrip("-").isdigit() else None
        self.me = None

    @property
    def enabled(self) -> bool:
        return bool(self.token)

    def call(self, method: str, **params):
        r = requests.post(API.format(token=self.token, method=method), json=params, timeout=40)
        data = r.json()
        if not data.get("ok"):
            raise RuntimeError(f"Telegram {method}: {data.get('description')}")
        return data["result"]

    def collect(self, state: dict) -> list[dict]:
        st = state.setdefault("telegram", {})
        self.me = self.call("getMe")
        updates = self.call("getUpdates", offset=st.get("offset", 0), timeout=0,
                            allowed_updates=["message"])
        msgs = []
        for u in updates:
            st["offset"] = u["update_id"] + 1
            m = u.get("message") or {}
            text = m.get("text") or m.get("caption") or ""
            frm = m.get("from") or {}
            chat = m.get("chat") or {}
            if not text or frm.get("is_bot") or m.get("is_automatic_forward"):
                continue
            private = chat.get("type") == "private"
            is_owner = private and self.owner_id is not None and frm.get("id") == self.owner_id
            replied_to = (m.get("reply_to_message") or {})
            context = (replied_to.get("text") or replied_to.get("caption") or "")[:300]
            addressed = (
                private
                or (replied_to.get("from") or {}).get("id") == self.me["id"]
                or f"@{self.me.get('username', '')}".lower() in text.lower()
                or bool(replied_to.get("is_automatic_forward"))  # kanal postiga izoh
            )
            msgs.append({
                "key": f"tg:{chat.get('id')}:{m.get('message_id')}",
                "source": "telegram", "account": self.cfg["name"],
                "topic": "barcha loyihalar", "trading": self.cfg.get("trading", False),
                "author": frm.get("username") or frm.get("first_name") or "?",
                "author_id": str(frm.get("id")),
                "text": text[:2000], "context": context,
                "private": private, "is_owner": is_owner,
                "group": chat.get("title", ""),
                "addressed": addressed,
                "ref": {"chat_id": chat.get("id"), "message_id": m.get("message_id")},
                "photo": (m.get("photo") or [{}])[-1].get("file_id"),
            })
        return msgs

    def reply(self, msg: dict, text: str) -> None:
        self.call("sendMessage", chat_id=msg["ref"]["chat_id"], text=text,
                  reply_parameters={"message_id": msg["ref"]["message_id"],
                                    "allow_sending_without_reply": True})

    def notify_owner(self, text: str) -> None:
        if not self.owner_id:
            log.warning("TELEGRAM_OWNER_ID yo'q — egasiga xabar yuborilmadi")
            return
        for i in range(0, len(text), 3900):
            self.call("sendMessage", chat_id=self.owner_id, text=text[i:i + 3900])
