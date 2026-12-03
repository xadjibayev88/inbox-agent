"""Instagram (Instagram Login API, graph.instagram.com): izohlar va Direct xabarlar.

Izohlar uchun ruxsat: instagram_business_manage_comments.
Direct uchun ruxsat: instagram_business_manage_messages. Bu ruxsat bo'lmasa, DM qismi
o'zi o'chadi, izohlar esa ishlashda davom etadi.
"""
from __future__ import annotations

import logging
import os

import requests

from . import igapi
from .store import ts_parse, window_start

log = logging.getLogger("inbox")
API = "https://graph.instagram.com/v23.0"


class Instagram:
    def __init__(self, acc: dict, media_to_scan: int = 8):
        self.acc = acc
        self.token = os.environ.get(acc["token_env"], "").strip()
        self.media_to_scan = media_to_scan
        self.me: dict = {}
        self.dm_ok = True

    @property
    def enabled(self) -> bool:
        return bool(self.token)

    def _req(self, method: str, path: str, **kw) -> dict:
        if "params" in kw:
            kw["params"] = igapi.fields(self.token, path, kw["params"])
        r = requests.request(method, igapi.url(self.token, self.acc["token_env"], path),
                             headers={"Authorization": f"Bearer {self.token}"}, timeout=40, **kw)
        try:
            data = r.json() if r.content else {}
        except ValueError:
            data = {}
        if path == "me" and igapi.is_fb(self.token) and "id" in data:
            data.setdefault("user_id", data["id"])
        if r.status_code >= 400:
            raise RuntimeError(f"Instagram {path}: {(data.get('error') or {}).get('message', r.text[:200])}")
        return data

    def _base(self) -> dict:
        return {"account": self.acc["name"], "topic": self.acc.get("topic", ""),
                "trading": self.acc.get("trading", False), "is_owner": False}

    def collect(self, state: dict) -> list[dict]:
        st = state.setdefault("instagram", {}).setdefault(self.acc["name"], {})
        self.me = self._req("GET", "me", params={"fields": "user_id,username"})
        if "since" not in st and self.acc.get("backfill_hours"):
            # yangi ulangan akkaunt: oxirgi N soatdagi izohlarga ham javob beriladi (aks holda birinchi ishga tushish o'tkazib yuboradi)
            from datetime import timedelta

            from .store import iso, now
            st["since"] = iso(now() - timedelta(hours=int(self.acc["backfill_hours"])))
        since, first_run = window_start(st)
        if os.environ.get("IG_BACKFILL_DAYS", "").strip().isdigit():
            # egasining buyrug'i bilan bir martalik: oxirgi N kundagi javobsiz izohlarga ham javob beriladi
            from datetime import timedelta

            from .store import now
            since, first_run = now() - timedelta(days=int(os.environ["IG_BACKFILL_DAYS"])), False
        msgs: list[dict] = []
        seen = {"izoh": 0, "eski": 0, "o'zimiz": 0, "javob_bor": 0}
        media = self._req("GET", "me/media", params={"fields": "id,caption,timestamp",
                                                     "limit": self.media_to_scan}).get("data", [])
        for md in media:
            comments = self._req("GET", f"{md['id']}/comments",
                                 params={"fields": "id,text,username,timestamp,from,replies{username}",
                                         "limit": 50}).get("data", [])
            for c in comments:
                seen["izoh"] += 1
                ts = ts_parse(c["timestamp"])
                if first_run or ts <= since:
                    seen["eski"] += 1
                    continue
                if c.get("username") == self.me.get("username"):
                    seen["o'zimiz"] += 1
                    continue
                replies = (c.get("replies") or {}).get("data", [])
                if any(x.get("username") == self.me.get("username") for x in replies):
                    seen["javob_bor"] += 1
                    continue  # status-agent/faollik.py yoki o'zimiz allaqachon javob berganmiz
                msgs.append({**self._base(), "key": f"ig:c:{c['id']}", "source": "instagram",
                             "author": c.get("username", "?"), "author_id": (c.get("from") or {}).get("id", ""),
                             "text": (c.get("text") or "")[:2000],
                             "context": (md.get("caption") or "")[:300],
                             "private": False, "addressed": True,
                             "ref": {"kind": "comment", "id": c["id"]}})
        log.info("%s: %d post, %s, oyna: %s%s", self.acc["name"], len(media), seen, since.isoformat()[:16],
                 " (birinchi ishga tushish)" if first_run else "")
        if self.dm_ok:
            try:
                msgs += self._collect_dm(since, first_run)
            except RuntimeError as e:
                self.dm_ok = False
                log.warning("%s: Direct o'qilmadi (ruxsat yo'q bo'lishi mumkin): %s", self.acc["name"], e)
        return msgs

    def _collect_dm(self, since, first_run: bool) -> list[dict]:
        convs = self._req("GET", "me/conversations", params={
            "platform": "instagram", "limit": 20,
            "fields": "messages.limit(3){id,message,from,created_time}"}).get("data", [])
        out = []
        my_id = str(self.me.get("user_id") or self.me.get("id"))
        for cv in convs:
            items = (cv.get("messages") or {}).get("data", [])
            if not items:
                continue
            last = items[0]  # eng yangisi birinchi
            frm = last.get("from") or {}
            if str(frm.get("id")) == my_id or not last.get("message"):
                continue  # oxirgi xabar bizniki — javob berilgan
            ts = ts_parse(last["created_time"])
            if first_run or ts <= since:
                continue
            out.append({**self._base(), "key": f"ig:dm:{last['id']}", "source": "instagram_dm",
                        "author": frm.get("username", "?"), "author_id": str(frm.get("id")),
                        "text": last["message"][:2000], "context": "", "private": True, "addressed": True,
                        "ref": {"kind": "dm", "recipient": frm.get("id")}})
        return out

    def reply(self, msg: dict, text: str) -> None:
        if msg["ref"]["kind"] == "comment":
            self._req("POST", f"{msg['ref']['id']}/replies", data={"message": text})
        else:
            self._req("POST", "me/messages", json={"recipient": {"id": msg["ref"]["recipient"]},
                                                   "message": {"text": text}})
