"""Izoh javoblari har xil bo'lsin (egasi buyrug'i 2026-12-22: «ko'pi bir xil bo'lib qolyapti»).

1) Ishlatilgan iboralar faylda eslab qolinadi (workflow keshi) — ish qayta boshlansa ham yaqinda chiqqan ibora qaytmaydi.
2) Yakunlovchi gaplarni bepul modellar to'p-to'p yozib beradi (bitta so'rovda LINES_ASK ta). Model band bo'lsa — bank.
"""
from __future__ import annotations

import json
import logging
import random
import re
from pathlib import Path

log = logging.getLogger("inbox")
FILE = Path(".fast_variety.json")  # shaxsiy ma'lumot yo'q: faqat o'zimizning iboralar
KEEP_LINES = 400      # shuncha oxirgi gap bilan solishtiriladi
LINES_ASK = 40        # bitta model so'rovida so'raladigan gaplar
POOL_LOW = 8          # tayyor gaplar shundan kamaysa — yangilari so'raladi
SIMILAR = 0.5         # so'zlarining yarmidan ko'pi bir xil bo'lsa — takror hisoblanadi
MIN_LEN, MAX_LEN = 12, 110

_recent: dict[str, list[str]] = {}
_lines: list[str] = []
_pool: list[str] = []


def load() -> None:
    try:
        d = json.loads(FILE.read_text(encoding="utf-8"))
        _recent.update({str(k): [str(x) for x in v] for k, v in d.get("recent", {}).items()})
        _lines[:] = [str(x) for x in d.get("lines", [])][-KEEP_LINES:]
        _pool[:] = [str(x) for x in d.get("pool", [])]
    except (OSError, ValueError, AttributeError, TypeError):
        pass


def save() -> None:
    FILE.write_text(json.dumps({"recent": _recent, "lines": _lines[-KEEP_LINES:], "pool": _pool}, ensure_ascii=False), encoding="utf-8")


def pick(bank: str, options: list[str], rnd: random.Random | None = None) -> str:
    """Bankdan tanlaydi: oxirgi ~75% ishlatilganlar qaytmaydi."""
    rnd = rnd or random
    used = _recent.setdefault(bank, [])
    block = set(used[-(len(options) * 3 // 4):]) if len(options) > 1 else set()
    choice = rnd.choice([o for o in options if o not in block] or options)
    used.append(choice)
    del used[:-len(options)]
    return choice


def _words(t: str) -> set[str]:
    return set(re.findall(r"[^\W\d_]{3,}", t.lower().replace("ʻ", "'").replace("‘", "'")))


def is_repeat(line: str, against: list[str]) -> bool:
    w = _words(line)
    if not w:
        return line in against
    return any(len(w & o) / min(len(w), len(o)) > SIMILAR for o in map(_words, against) if o)


# Rasmiy qoidalar: va'da, sovg'a, narx, havola, boshqa akkaunt yozilmaydi; tekshirilmagan koreyscha so'z ham.
_BAD = re.compile(r"https?:|www\.|@|#|\d|sovg'a|yutuq|bepul|chegirma|narx|so'm|dollar|kafolat|va'da|[\uac00-\ud7a3\u0400-\u04ff]", re.I)


def clean(items: object, against: list[str]) -> list[str]:
    out: list[str] = []
    for raw in items if isinstance(items, list) else []:
        t = " ".join(str(raw).split()).replace("ʻ", "'").replace("‘", "'").replace("’", "'")
        if MIN_LEN <= len(t) <= MAX_LEN and not _BAD.search(t) and not is_repeat(t, against + out):
            out.append(t)
    return out


PROMPT = """Go Topic (koreys tilini o'zbekcha o'rgatadigan ilova, maskoti Ho'ri yo'lbarscha) Instagram izohlariga
javob oxiriga qo'shiladigan {n} ta qisqa gap yoz. O'zbek tilida, lotin yozuvida, imlosi to'g'ri.
- Har biri 4–12 so'z, iliq, tirik odam yozgandek. Yarmi hazil, qolgani savol, tabrik yoki kichik maslahat.
- Hammasi mazmunan HAR XIL: bir xil so'z bilan boshlanmasin, bir xil hazil va qolip takrorlanmasin.
- 0–1 ta smaylik, har xil. Undov so'zlar («Hahaha», «Voy-voy») ko'pi bilan ikkitasida.
- Mavzular: dorama, K-pop, Seul, koreys taomi, o'qish odati, do'stlar, sayohat, Ho'ri, hangul yozish, talaffuz, kundalik hayot.
- Raqam, havola, sovg'a, narx, va'da, fakt da'vosi va koreyscha yozuv ISHLATMA.
Bularga o'xshatma (yaqinda ishlatilgan):
{recent}
Faqat JSON qaytar: {{"items": ["...", "..."]}}"""


def refill(ask) -> int:
    """Tayyor gaplar kamaysa modeldan yangilarini oladi. ask(prompt, validate) — llm.ask_json."""
    if len(_pool) >= POOL_LOW:
        return 0
    against = _lines + _pool

    def validate(d):
        if len(clean(d.get("items") if isinstance(d, dict) else None, against)) < LINES_ASK // 4:
            raise ValueError("yangi gaplar kam")

    prompt = PROMPT.format(n=LINES_ASK, recent="\n".join(f"- {x}" for x in _lines[-25:]) or "- (yo'q)")
    fresh = clean(ask(prompt, validate).get("items"), against)
    _pool.extend(fresh)
    return len(fresh)


def line(bank: str, options: list[str], rnd: random.Random | None = None) -> str:
    """Yakunlovchi gap: avval model yozgan yangi gap, bo'lmasa bankdan (yaqinda chiqmagani)."""
    text = _pool.pop(0) if _pool else pick(bank, options, rnd)
    _lines.append(text)
    del _lines[:-KEEP_LINES]
    return text
