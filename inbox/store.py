"""Holat (state.json) va xabarlar jurnali (brain/log.jsonl). Ikkalasi ham repoga commit qilinadi.

BRAIN_KEY (istalgan uzun parol) berilgan bo'lsa, fayllar shifrlangan holda saqlanadi:
brain/state.json.enc va brain/log.jsonl.enc. Repo public bo'lsa ham obunachilarning xabarlarini
hech kim o'qiy olmaydi. GitHub Actions'da kalitsiz ochiq fayl yozish taqiqlangan.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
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


def _fernet():
    secret = os.environ.get("BRAIN_KEY", "").strip()
    if not secret:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            raise RuntimeError("BRAIN_KEY secret yo'q — xabarlar ochiq holda saqlanmaydi (README: Secrets)")
        return None
    from cryptography.fernet import Fernet
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(secret.encode()).digest()))


def _path(p: Path) -> Path:
    return p.with_name(p.name + ".enc") if os.environ.get("BRAIN_KEY", "").strip() else p


def _read(p: Path) -> str:
    f, path = _fernet(), _path(p)
    if not path.exists():
        return ""
    data = path.read_bytes()
    return (f.decrypt(data) if f else data).decode("utf-8")


def _write(p: Path, text: str) -> None:
    f, path = _fernet(), _path(p)
    path.parent.mkdir(exist_ok=True)
    data = text.encode("utf-8")
    path.write_bytes(f.encrypt(data) if f else data)


def load_state() -> dict:
    text = _read(STATE)
    return json.loads(text) if text else {}


def save_state(state: dict) -> None:
    _write(STATE, json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True))


def append_log(entries: list[dict]) -> None:
    if not entries:
        return
    _write(LOG, _read(LOG) + "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries))


def read_log(since: datetime | None = None) -> list[dict]:
    out = []
    for line in _read(LOG).splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if since is None or parse(e["ts"]) >= since:
            out.append(e)
    return out


def prune_log(keep_days: int) -> None:
    keep = read_log(now() - timedelta(days=keep_days))
    if _path(LOG).exists():
        _write(LOG, "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in keep))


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
