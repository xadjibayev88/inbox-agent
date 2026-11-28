"""Kunlik xulosa: oxirgi 24 soatda nima keldi, nimaga javob berildi, nima egasini kutyapti."""
from __future__ import annotations

import json
import logging
import sys
from collections import Counter
from datetime import timedelta
from pathlib import Path

from . import store

log = logging.getLogger("inbox")


def build(hours: int = 24) -> str:
    items = store.read_log(store.now() - timedelta(hours=hours))
    if not items:
        return f"Oxirgi {hours} soatda yangi xabar yo'q."
    by_src = Counter(f"{e['source']}/{e['account']}" for e in items)
    by_cat = Counter(e["category"] for e in items)
    sent = sum(1 for e in items if e.get("sent"))
    blocked = [e for e in items if e.get("blocked")]
    waiting = [e for e in items if e.get("notify")]
    lines = [f"Xulosa (oxirgi {hours} soat)",
             f"Jami: {len(items)} xabar, {sent} tasiga javob berildi.",
             "Manbalar: " + ", ".join(f"{k} {v}" for k, v in by_src.most_common()),
             "Turlari: " + ", ".join(f"{k} {v}" for k, v in by_cat.most_common())]
    if waiting:
        lines.append(f"\nSizni kutayotganlar ({len(waiting)}):")
        lines += [f"• [{e['source']}/{e['account']}] {e['author']}: {e['text'][:160]} — {e.get('note', '')}"
                  for e in waiting[:15]]
    if blocked:
        lines.append(f"\nFiltr to'xtatgan javoblar ({len(blocked)}):")
        lines += [f"• {e['author']}: {e['blocked']}" for e in blocked[:10]]
    return "\n".join(lines)


def status_text(state: dict) -> str:
    probs = state.get("last_problems") or []
    return (f"Oxirgi ishga tushish: {state.get('last_run', 'hali yoq')} (UTC)\n"
            + ("Muammolar:\n" + "\n".join(f"• {p}" for p in probs) if probs else "Muammo yo'q."))


def main() -> int:
    logging.basicConfig(level=logging.INFO)
    from .telegram import Telegram
    cfg = json.loads((Path(__file__).resolve().parent.parent / "config.json").read_text(encoding="utf-8"))
    tg = Telegram(cfg["telegram"])
    if not tg.enabled:
        log.error("INBOX_BOT_TOKEN yo'q")
        return 1
    tg.notify_owner(build(24))
    return 0


if __name__ == "__main__":
    sys.exit(main())
