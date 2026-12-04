"""«Istalgan so'zni izohga yozing — koreyschasini aytaman» o'yini (egasi buyrug'i 2026-12-04, @gotopic.uz).

Izohdagi so'z yoki qisqa ibora koreyschaga tarjima qilinadi: avval kurs lug'ati (aniq), topilmasa bepul
modellar zanjiri (bitta so'rovda bir nechta izoh). Javob o'zbekcha + koreyscha aralash, har safar boshqacha.
inbox.fast har daqiqada chaqiradi, shuning uchun izohlarga kechikmasdan javob boradi.
"""
from __future__ import annotations

import json
import logging
import random
import re
from pathlib import Path

from . import hangul

log = logging.getLogger("inbox")
TRIGGER = "istalgan so'zni izohga"
MAX_WORDS = 6
_DICT: dict[str, str] | None = None

# ---- Hangul → lotin (soddalashtirilgan Revised Romanization, o'zbekcha o'qishga yaqin) ----
_INI = ["g", "kk", "n", "d", "tt", "r", "m", "b", "pp", "s", "ss", "", "j", "jj", "ch", "k", "t", "p", "h"]
_VOW = ["a", "e", "ya", "ye", "o", "e", "yo", "ye", "o", "wa", "we", "we", "yo", "u", "wo", "we", "wi", "yu", "u", "ui", "i"]
_VOW_FIX = {4: "o", 5: "e", 8: "o", 13: "u", 18: "u"}  # ㅓ→o, ㅔ→e, ㅗ→o, ㅜ→u, ㅡ→u (taxminiy)
_FIN = ["", "k", "k", "k", "n", "n", "n", "t", "l", "k", "m", "l", "l", "l", "p", "l", "m", "p", "p", "t", "t", "ng", "t", "t",
        "k", "t", "p", "t"]


_NASAL = {"k": "ng", "p": "m", "t": "n"}


def romanize(text: str) -> str:
    out = []
    for n, ch in enumerate(text):
        c = ord(ch) - 0xAC00
        if 0 <= c < 11172:
            i, v, f = c // 588, (c % 588) // 28, c % 28
            fin = _FIN[f]
            nxt = ord(text[n + 1]) - 0xAC00 if n + 1 < len(text) else -1
            if fin in _NASAL and 0 <= nxt < 11172 and _INI[nxt // 588] in ("n", "m"):
                fin = _NASAL[fin]  # 감사합니다 → gamsahamnida
            out.append(_INI[i] + _VOW_FIX.get(v, _VOW[v]) + fin)
        else:
            out.append(ch)
    return "".join(out).strip()


def is_post(caption: str) -> bool:
    c = (caption or "").lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'")
    return TRIGGER in c


def _norm(text: str) -> str:
    t = (text or "").lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'").replace("`", "'")
    t = re.sub(r"@\w[\w.]*", " ", t)
    t = re.sub(r"[^\w\s'-]", " ", t, flags=re.U)
    return " ".join(t.split())


def word_of(text: str) -> str:
    """Izohdagi tarjima qilinadigan qism; juda uzun yoki bo'sh bo'lsa — bo'sh."""
    t = _norm(text)
    return t if t and len(t.split()) <= MAX_WORDS and len(t) <= 60 else ""


def lookup(word: str) -> str:
    global _DICT
    if _DICT is None:
        _DICT = json.loads((Path(__file__).parent / "data" / "uz_ko.json").read_text(encoding="utf-8"))
    return _DICT.get(word, "")


# ---- Javob matni: har safar boshqacha, o'zbekcha + koreyscha ----
_KO_CHEER = [("화이팅", "hwaiting"), ("대박", "daebak"), ("최고", "chego"), ("잘했어요", "jalhessoyo"), ("멋져요", "motjoyo"),
             ("좋아요", "joayo"), ("짱", "jjang"), ("완벽해요", "wanbyokheyo"), ("귀여워요", "kwiyowoyo"), ("우와", "uwa")]
_HEAD = ["{uz} → {ko} ({rom})", "«{uz}» koreyschada: {ko} ({rom})", "{ko} — {rom} = «{uz}»", "{uz} = {ko} 🇰🇷 ({rom})",
         "Koreyslar «{uz}» ni shunday deydi: {ko} ({rom})", "{ko} ({rom}) — bu «{uz}» degani"]
_EMO = ["🇰🇷", "🐯", "✨", "😄", "😂", "🔥", "💜", "🤩", "👏", "😎", "🥳", "🎉"]
_TAILS = ["Endi buni do'stingizga koreyscha ayting {e}", "Talaffuzini Go Topic'da eshiting 🎧{e}",
          "Yana bitta so'z yozing, tarjima qilamiz {e}", "Saqlab qo'ying, dorama ko'rganda kerak bo'ladi {e}",
          "Ho'ri yo'lbarscha ham shu so'zni yaxshi ko'radi {e}", "Bugungi yangi so'zingiz tayyor {e}",
          "Endi siz ham ozgina koreyscha bilasiz {e}", "Yangi yilgacha 100 ta so'z yig'amizmi? {e}",
          "Do'stingizni belgilang, u qaysi so'zni so'rarkan? {e}", "Ilovada shu so'z bilan mashq qiling {e}"]
_used: set[str] = set()


def compose(uz: str, ko: str, rom: str = "", rnd: random.Random | None = None) -> str:
    rnd = rnd or random
    rom = rom or romanize(ko)
    for _ in range(20):
        cheer, cheer_r = rnd.choice(_KO_CHEER)
        head = rnd.choice(_HEAD).format(uz=uz, ko=ko, rom=rom)
        tail = rnd.choice(_TAILS).format(e="".join(rnd.sample(_EMO, 2)))
        txt = f"{head} {rnd.choice(_EMO)}\n{cheer}! ({cheer_r}) {tail}"
        if txt not in _used:
            break
    _used.add(txt)
    return txt


def nudge(rnd: random.Random | None = None) -> str:
    """So'z topilmagan izohga (uzun gap, emoji): o'yinga qaytaruvchi kulgili javob."""
    rnd = rnd or random
    cheer, cheer_r = rnd.choice(_KO_CHEER)
    return f"{cheer}! ({cheer_r}) {rnd.choice(_EMO)} Bitta so'z yozing, koreyschasini aytamiz! " + hangul.fun_line(rnd, cta=False)


# ---- Modeldan tarjima (lug'atda yo'q so'zlar) ----
PROMPT = """Sen koreys tili o'qituvchisisan. Har bir o'zbekcha (yoki ruscha) so'z/iborani koreyschaga tarjima qil:
eng ko'p ishlatiladigan, oddiy, odobli shakl (ibora bo'lsa -요 uslubida). Faqat JSON qaytar:
{{"items":[{{"id":"...","ko":"Hangul","uz":"so'zning to'g'ri o'zbekcha yozilishi","ok":true}}]}}
So'kinish, haqorat, siyosat, 18+ yoki ma'nosiz harflar bo'lsa: "ok": false va "ko": "".
So'zlar:
{items}"""


def translate(words: dict[str, str]) -> dict[str, dict]:
    """{id: so'z} → {id: {ko, uz}}. Lug'at birinchi, qolgani bitta model so'rovida."""
    out, ask = {}, {}
    for k, w in words.items():
        ko = lookup(w)
        if ko:
            out[k] = {"ko": ko, "uz": w}
        else:
            ask[k] = w
    if not ask:
        return out
    from . import llm

    def validate(d):
        items = {str(i.get("id")): i for i in (d.get("items") or [])}
        if not set(ask) <= set(items):
            raise ValueError("ba'zi so'zlarga tarjima yo'q")

    try:
        data = llm.ask_json(PROMPT.format(items="\n".join(f'{k}: {w}' for k, w in ask.items())), validate)
    except Exception as e:  # noqa: BLE001
        log.warning("tarjima: modellar javob bermadi: %s", str(e)[:200])
        return out
    for i in data.get("items", []):
        k, ko = str(i.get("id")), (i.get("ko") or "").strip()
        if k in ask and i.get("ok", True) and ko and re.search(r"[가-힣]", ko) and len(ko) <= 40:
            out[k] = {"ko": ko, "uz": (i.get("uz") or ask[k]).strip()[:40] or ask[k]}
        elif k in ask:
            out[k] = {"ko": "", "uz": ask[k], "skip": True}
    return out
