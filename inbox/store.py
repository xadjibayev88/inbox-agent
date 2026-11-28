"""Holat (state.json) va xabarlar jurnali (brain/log.jsonl). Ikkalasi ham repoga commit qilinadi."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "brain" / "state.json"
LOG = ROOT / "brain" / "log.jsonl"


def now() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime | None = None) -> str:
    return (dt or now()).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def load_state() -> dict:
    if STATE.exists():
        return json.loads(STATE.read_text(encoding="utf-8"))
    return {}


def save_state(state: dict) -> None:
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")


def append_log(entries: list[dict]) -> None:
    if not entries:
        return
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")


def read_log(since: datetime | None = None) -> list[dict]:
    if not LOG.exists():
        return []
    out = []
    for line in LOG.read_text(encoding="utf-8").splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if since is None or parse(e["ts"]) >= since:
            out.append(e)
    return out


def prune_log(keep_days: int) -> None:
    keep = read_log(now() - timedelta(days=keep_days))
    if LOG.exists():
        LOG.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in keep), encoding="utf-8")


def seen(state: dict, key: str) -> bool:
    return key in state.setdefault("seen", {})


def mark_seen(state: dict, key: str) -> None:
    state.setdefault("seen", {})[key] = iso()


def prune_seen(state: dict, keep_days: int) -> None:
    cut = now() - timedelta(days=keep_days)
    state["seen"] = {k: v for k, v in state.get("seen", {}).items() if parse(v) >= cut}


def ts_parse(ts: str) -> datetime:
    """'2026-11-28T10:00:00Z' va '2026-11-28T10:00:00+0000' ko'rinishlarini o'qiydi."""
    ts = ts.replace("Z", "+00:00")
    if len(ts) > 5 and ts[-5] in "+-" and ts[-3] != ":":
        ts = ts[:-2] + ":" + ts[-2:]
    return datetime.fromisoformat(ts)


def window_start(st: dict, days: int = 7) -> tuple[datetime, bool]:
    """Qaysi vaqtdan keyingi xabarlarga qaraymiz. Birinchi ishga tushishda (True) eski xabarlarga
    javob berilmaydi; keyin oxirgi `days` kunni ko'rib, takrorni 'seen' ro'yxati to'xtatadi."""
    if "since" not in st:
        st["since"] = iso()
        return now(), True
    return max(parse(st["since"]), now() - timedelta(days=days)), False
