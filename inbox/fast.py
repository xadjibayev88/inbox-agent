"""Tezkor izoh javoblari (har 5 daqiqada, modelsiz): ism → Hangul va viktorina postlari.

Holat faylisiz ishlaydi: javob berilganmi — Instagram'dagi replies dan bilinadi.
Asosiy inbox bu izohlarni o'zi javob bermaydi (ikki marta javob bo'lmasligi uchun).
python -m inbox.fast
"""
from __future__ import annotations

import json
import logging
from collections import Counter
from pathlib import Path

from . import hangul
from .instagram import Instagram

log = logging.getLogger("inbox")
MAX_PER_RUN = 40
MAX_PER_AUTHOR = 3   # bitta odamning bitta postdagi izohlariga ko'pi bilan 3 javob (spam himoyasi)
MEDIA = 15


def run_account(ig: Instagram) -> int:
    me = ig._req("GET", "me", params={"fields": "user_id,username"}).get("username")
    sent = 0
    media = ig._req("GET", "me/media", params={"fields": "id,caption", "limit": MEDIA}).get("data", [])
    for md in media:
        cap = md.get("caption") or ""
        if not (hangul.quiz_for(cap) or hangul.is_trigger_post(cap)):
            continue
        comments = ig._req("GET", f"{md['id']}/comments",
                           params={"fields": "id,text,username,replies{username}", "limit": 100}).get("data", [])
        answered = Counter(c.get("username") for c in comments
                           if any(r.get("username") == me for r in (c.get("replies") or {}).get("data", [])))
        for c in comments:
            who = c.get("username")
            if sent >= MAX_PER_RUN or who == me or answered[who] >= MAX_PER_AUTHOR:
                continue
            if any(r.get("username") == me for r in (c.get("replies") or {}).get("data", [])):
                continue
            text = hangul.fast_reply(cap, c.get("text") or "")
            if not text:
                continue
            try:
                ig.reply({"ref": {"kind": "comment", "id": c["id"]}}, text)
                sent += 1
                answered[who] += 1
            except Exception as e:  # noqa: BLE001
                log.warning("%s: javob yuborilmadi: %s", ig.acc["name"], str(e)[:200])
    return sent


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = json.loads(Path("config.json").read_text(encoding="utf-8"))
    for acc in cfg["instagram"]:
        ig = Instagram(acc)
        if not ig.enabled:
            continue
        try:
            log.info("%s: %d ta tezkor javob", acc["name"], run_account(ig))
        except Exception as e:  # noqa: BLE001
            log.warning("%s: %s", acc["name"], str(e)[:200])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
