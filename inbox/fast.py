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


def run_once(accounts: list[Instagram]) -> int:
    total = 0
    for ig in accounts:
        try:
            n = run_account(ig)
            total += n
            if n:
                log.info("%s: %d ta tezkor javob", ig.acc["name"], n)
        except Exception as e:  # noqa: BLE001
            log.warning("%s: %s", ig.acc["name"], str(e)[:200])
    return total


def main(argv: list[str] | None = None) -> int:
    """python -m inbox.fast [--loop SONIYA --minutes DAQIQA] — GitHub jadvali ishonchsiz, shuning uchun bitta ish
    ichida uzluksiz aylanadi (har SONIYA da tekshiradi), tugagach workflow o'zini qayta ishga tushiradi."""
    import argparse
    import time

    ap = argparse.ArgumentParser()
    ap.add_argument("--loop", type=int, default=0)
    ap.add_argument("--minutes", type=int, default=0)
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = json.loads(Path("config.json").read_text(encoding="utf-8"))
    accounts = [ig for ig in (Instagram(acc) for acc in cfg["instagram"]) if ig.enabled]
    end = time.time() + a.minutes * 60
    rounds = sent = 0
    while True:
        sent += run_once(accounts)
        rounds += 1
        if not a.loop or time.time() + a.loop > end:
            break
        time.sleep(a.loop)
    log.info("tugadi: %d marta tekshirildi, %d ta javob", rounds, sent)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
