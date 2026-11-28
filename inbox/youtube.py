"""YouTube: kanal videolaridagi yangi izohlar va ularga javob.

O'qish uchun ham, javob uchun ham tokenda youtube.force-ssl ruxsati kerak. shorts-agent'dagi
eski tokenlar faqat youtube.upload bilan olingan, shuning uchun get_yt_token.py bilan
yangisini olish kerak (README).
"""
from __future__ import annotations

import logging
import os

import requests

from .store import ts_parse, window_start

log = logging.getLogger("inbox")
API = "https://www.googleapis.com/youtube/v3"


class YouTube:
    def __init__(self, acc: dict):
        self.acc = acc
        self.creds = {k: os.environ.get(acc[k], "").strip()
                      for k in ("client_id_env", "client_secret_env", "refresh_env")}
        self.access = None
        self.channel_id = acc.get("channel_id") or ""
        self.can_reply = True

    @property
    def enabled(self) -> bool:
        return all(self.creds.values())

    def _auth(self) -> dict:
        if not self.access:
            r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
                "client_id": self.creds["client_id_env"], "client_secret": self.creds["client_secret_env"],
                "refresh_token": self.creds["refresh_env"], "grant_type": "refresh_token"})
            r.raise_for_status()
            self.access = r.json()["access_token"]
        return {"Authorization": f"Bearer {self.access}"}

    def _get(self, path: str, **params) -> dict:
        r = requests.get(f"{API}/{path}", headers=self._auth(), params=params, timeout=30)
        if r.status_code == 403 and "insufficient" in r.text.lower():
            raise PermissionError("YouTube tokenida youtube.force-ssl ruxsati yo'q — get_yt_token.py bilan yangilang")
        r.raise_for_status()
        return r.json()

    def collect(self, state: dict) -> list[dict]:
        st = state.setdefault("youtube", {}).setdefault(self.acc["name"], {})
        if not self.channel_id:
            items = self._get("channels", part="id", mine="true").get("items", [])
            if not items:
                raise RuntimeError("YouTube kanal topilmadi")
            self.channel_id = items[0]["id"]
        since, first_run = window_start(st)
        data = self._get("commentThreads", part="snippet,replies", allThreadsRelatedToChannelId=self.channel_id,
                         order="time", maxResults=50, textFormat="plainText")
        msgs = []
        for th in data.get("items", []):
            top = th["snippet"]["topLevelComment"]
            sn = top["snippet"]
            ts = ts_parse(sn["publishedAt"])
            if first_run or ts <= since:
                continue  # birinchi ishga tushishda eski izohlarga javob bermaymiz
            if (sn.get("authorChannelId") or {}).get("value") == self.channel_id:
                continue
            replies = (th.get("replies") or {}).get("comments", [])
            if any((c["snippet"].get("authorChannelId") or {}).get("value") == self.channel_id for c in replies):
                continue
            msgs.append({
                "key": f"yt:{top['id']}", "source": "youtube", "account": self.acc["name"],
                "topic": self.acc.get("topic", ""), "trading": self.acc.get("trading", False),
                "author": sn.get("authorDisplayName", "?"),
                "author_id": (sn.get("authorChannelId") or {}).get("value", ""),
                "text": sn.get("textDisplay", "")[:2000], "context": f"video {sn.get('videoId', '')}",
                "private": False, "is_owner": False, "addressed": True,
                "ref": {"parent_id": top["id"]},
            })
        return msgs

    def reply(self, msg: dict, text: str) -> None:
        if not self.can_reply:
            raise PermissionError("YouTube javob ruxsati yo'q")
        r = requests.post(f"{API}/comments", params={"part": "snippet"}, headers=self._auth(), timeout=30,
                          json={"snippet": {"parentId": msg["ref"]["parent_id"], "textOriginal": text}})
        if r.status_code == 403:
            self.can_reply = False
            raise PermissionError(f"YouTube javob rad etildi: {r.text[:200]}")
        r.raise_for_status()
