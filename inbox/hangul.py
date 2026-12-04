"""Ismni koreyscha (Hangul) yozish — «Ismingizni izohga yozing, koreyschasini yozib beramiz» postlari uchun.

Egasi buyrug'i (2026-12-03): shu postdagi har bir izohga ism(lar)ning koreyscha yozilishi bilan javob beriladi.
LLM ishlatilmaydi: qoidaga asoslangan, koreys tilidagi chet so'zlar yozilishi (외래어 표기) uslubida.
Malika → 말리카, Aziz → 아지즈, Dilnoza → 딜노자, Jasur → 자수르, Islom → 이슬롬.
"""
from __future__ import annotations

import random
import re

# Postni tanish: sarlavhada shu iboralardan biri bo'lsa, izohlar ism deb qaraladi
TRIGGERS = ("ismingiz koreyscha", "ismingizni izohga", "koreyschasini yozib beramiz")

CYR = {
    "ш": "sh", "ч": "ch", "ў": "o'", "ғ": "g'", "қ": "q", "ҳ": "h", "ё": "yo", "ю": "yu", "я": "ya", "е": "e",
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ж": "j", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l",
    "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "x", "ц": "s",
    "ъ": "", "ь": "", "э": "e", "ы": "i", "щ": "sh",
}
ONSET = {"g": 0, "g'": 0, "n": 2, "d": 3, "l": 5, "r": 5, "m": 6, "b": 7, "v": 7, "s": 9, "sh": 9,
         "j": 12, "z": 12, "ch": 14, "k": 15, "q": 15, "t": 16, "f": 17, "p": 17, "h": 18, "x": 18}
VOWEL = {"a": 0, "e": 5, "i": 20, "o": 8, "o'": 8, "u": 13,
         "ya": 2, "ye": 7, "yi": 20, "yo": 12, "yo'": 12, "yu": 17}
IOTA = {"a": "ya", "o": "yo", "o'": "yo'", "u": "yu", "e": "ye", "i": "i"}   # sha → 샤, shu → 슈
CODA = {"n": 4, "m": 16, "l": 8, "k": 1, "q": 1, "p": 17, "ng": 21}
NOT_NAMES = {
    "zor", "zo'r", "rahmat", "raxmat", "salom", "assalomu", "alaykum", "ha", "yo'q", "yoq", "super", "wow", "vau",
    "klass", "class", "zur", "ajoyib", "qoyil", "zo'rku", "menda", "men", "meni", "mani", "ismim", "ism", "isim",
    "mening", "bu", "va", "ok", "okay", "yes", "no", "nice", "good", "cool", "lol", "haha", "xaxa", "omg", "the",
    "and", "my", "name", "is", "please", "iltimos", "menikiyam", "meniki", "menikini", "yozing", "yozib", "bering",
    "ber", "qani", "qaniydi", "koreyscha", "koreys", "go", "topic", "gotopic", "app", "ilova", "zo'r-ku", "uzbek",
    "o'zbek", "yaxshi", "zo'rsiz", "zorsiz", "kerak", "manga", "menga", "bizga", "xop", "xo'p", "hop", "mani", "ismi",
}
NAME_RE = re.compile(r"(?:ismim|isimim|ismi|mening ismim|my name is|name)\s*[:\-—]?\s*([^\s,.!?]+(?:\s+[^\s,.!?]+){0,4})", re.I)


def _latin(word: str) -> str:
    w = word.lower().replace("ʻ", "'").replace("ʼ", "'").replace("‘", "'").replace("’", "'").replace("`", "'")
    w = "".join(CYR.get(c, c) for c in w)
    return w.replace("kh", "x").replace("w", "v").replace("c", "k").replace("ph", "f")


def _units(w: str) -> list[tuple[str, str]]:
    """Harflarni tovush birliklariga bo'ladi: ('C','sh'), ('V','yo'), ..."""
    out: list[tuple[str, str]] = []
    i = 0
    while i < len(w):
        two, ch = w[i:i + 2], w[i]
        if two in ("sh", "ch", "g'", "o'"):
            out.append(("V", "o'") if two == "o'" else ("C", two))
            i += 2
            continue
        if ch == "y":
            nxt = w[i + 1:i + 3]
            v = "o'" if nxt == "o'" else w[i + 1:i + 2]
            if v in IOTA:
                out.append(("V", "y" + v))
                i += 1 + len(v)
            else:
                out.append(("V", "i"))    # ay, oy → 아이, 오이
                i += 1
            continue
        if ch in "aeiou":
            out.append(("V", ch))
        elif ch in ONSET:
            out.append(("C", ch))
        i += 1  # ' va boshqa belgilar tashlanadi
    # ng — faqat undoshdan oldin yoki oxirida (Shabnam emas, Mingbuloq)
    fixed: list[tuple[str, str]] = []
    for j, u in enumerate(out):
        if u == ("C", "g") and fixed and fixed[-1] == ("C", "n") and (j + 1 == len(out) or out[j + 1][0] == "C"):
            fixed[-1] = ("C", "ng")
            continue
        fixed.append(u)
    return fixed


def _syl(on: int, v: int, t: int = 0) -> list[int]:
    return [on, v, t]


KOREAN_SURNAMES = {"kim": "김", "li": "이", "lee": "이", "pak": "박", "park": "박", "choi": "최", "chong": "정", "jung": "정",
                   "kang": "강", "yun": "윤", "jang": "장", "han": "한", "shin": "신", "song": "송"}


def to_hangul(word: str) -> str:
    """Bitta so'zni (ismni) Hangulga o'giradi. Bo'sh qator — o'girib bo'lmadi."""
    if _latin(word) in KOREAN_SURNAMES:
        return KOREAN_SURNAMES[_latin(word)]
    units = _units(_latin(word))
    if not any(k == "V" for k, _ in units):
        return ""
    syls: list[list[int]] = []
    for j, (kind, val) in enumerate(units):
        nxt = units[j + 1] if j + 1 < len(units) else None
        prev = units[j - 1] if j else None
        if kind == "V":
            onset = 11  # ㅇ
            v = val
            if prev and prev[0] == "C":
                onset = ONSET.get(prev[1], 11) if prev[1] != "ng" else 11
                if prev[1] == "sh":
                    v = IOTA.get(val, val) if not val.startswith("y") else val
                if prev[1] == "l" and syls and syls[-1][2] == 0:
                    syls[-1][2] = 8   # oraliq l → ㄹㄹ: Malika 말리카, Islom 이슬롬
            syls.append(_syl(onset, VOWEL.get(v, 18)))
            continue
        if nxt and nxt[0] == "V":
            continue          # keyingi bo'g'inning boshi
        if val in CODA and syls and syls[-1][2] == 0 and not (val in ("k", "q", "p") and nxt and nxt[1] == "l"):
            syls[-1][2] = CODA[val]
            continue
        if val == "ng":
            syls.append(_syl(2, 18))
            syls.append(_syl(0, 18))
            continue
        epv = 20 if val in ("sh", "ch", "j") else 18     # 시 / 치 / 지, qolganlari ㅡ
        syls.append(_syl(ONSET[val], epv))
    return "".join(chr(0xAC00 + (on * 21 + v) * 28 + t) for on, v, t in syls)


def is_trigger_post(caption: str) -> bool:
    c = (caption or "").lower()
    return any(t in c for t in TRIGGERS)


def extract_names(text: str) -> list[str]:
    """Izohdan ism(lar)ni oladi. Ism topilmasa — bo'sh ro'yxat (oddiy javob zanjiriga qaytadi)."""
    t = re.sub(r"[^\w\s'ʻʼ‘’`\-]", " ", text or "", flags=re.U).strip()
    m = NAME_RE.search(t)
    words = [w for w in (m.group(1) if m else t).split() if w.lower() not in ("va", "and", "bilan", "hamda")]
    if not words or len(words) > 3:
        return []
    names = []
    for w in words:
        w = w.strip("-'")
        lw = _latin(w)
        if not re.fullmatch(r"[a-z']{2,15}", lw) or lw in NOT_NAMES or lw.replace("'", "") in NOT_NAMES:
            return [] if not m else names
        names.append(w[:1].upper() + w[1:].lower())
    return names[:3]


TAILS = [
    "Endi ismingizni koreyscha yoza olasiz 🇰🇷",
    "Endi Koreyada sizni taniydiganlar ko'payadi 😂🇰🇷",
    "K-dorama titrlarida ko'rishamiz 🤣🎬",
    "Chiroyli chiqdi-a? 🇰🇷 Hangulni Go Topic'da o'rganing",
    "Koreyschada shunday yoziladi 🇰🇷",
    "Saqlab qo'ying 😉 Har bir bo'g'in — bitta kvadrat",
]


def reply_for(text: str, rnd: random.Random | None = None) -> str:
    """Izoh matni uchun tayyor javob yoki bo'sh qator."""
    names = extract_names(text)
    pairs = [(n, to_hangul(n)) for n in names]
    pairs = [(n, h) for n, h in pairs if h]
    if not pairs:
        return ""
    body = "\n".join(f"{n} → {h}" for n, h in pairs)
    return f"{body}\n{fun_line(rnd, cta=False)}"


# ---- Viktorina postlari: «Oxirgisini o'qing — javobni izohga yozing» ----
# Har viktorina: sarlavhadagi trigger ibora, to'g'ri javob variantlari (bo'shliq va belgilarsiz, kichik harf), javob matnlari.
QUIZZES = [
    {"trigger": "oxirgisini o'zingiz o'qing", "word": "아이스크림",
     "answers": ("muzqaymoq", "muzqaymok", "icecream", "aiseukeurim", "aysikrim", "ayskrim", "aiskrim", "ayskirim",
                 "aysekrim", "aiseukurim", "morojniy", "morojenoe", "мороженое", "морожный", "музқаймоқ", "айскрим"),
     "right": "To'g'ri! 🎉 아이스크림 = ice cream — muzqaymoq 🍦\nHangulni o'qishni allaqachon boshladingiz!",
     "wrong": "Yaqin! 😉 아이스크림 = a-i-seu-keu-rim → ice cream, ya'ni muzqaymoq 🍦"},
]
_PUNCT = re.compile(r"[\s'ʻʼ‘’`\-.,!?]+")


def _near(a: str, b: str, k: int = 2) -> bool:
    """Imlo xatosiga chidamli taqqoslash (Levenshtein ≤ k, so'z kamida 6 harf): «Musqaymoq» = «muzqaymoq»."""
    if len(a) < 6 or abs(len(a) - len(b)) > k:
        return False
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1] <= k


def quiz_for(caption: str) -> dict | None:
    c = (caption or "").lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'")
    return next((q for q in QUIZZES if q["trigger"] in c), None)


def quiz_reply(q: dict, text: str) -> str:
    """To'g'ri javob → tabrik; qisqa urinish (≤3 so'z) → to'g'ri javobni ko'rsatish; uzun matn → bo'sh (oddiy zanjir)."""
    t = (text or "").lower()
    flat = _PUNCT.sub("", t)
    if any(a in flat for a in q["answers"]) or any(_near(w, a) for w in _PUNCT.split(t) if w for a in q["answers"]):
        return q["right"]
    words = re.sub(r"[^\w\s'-]", " ", t, flags=re.U).split()
    if not 1 <= len(words) <= 3 or all(_latin(w).strip("'") in NOT_NAMES for w in words):
        return ""          # «Zo'r!», «Rahmat» — urinish emas, oddiy zanjirga qoladi
    return q["wrong"]


# ---- «Koreyscha ismingiz» o'yini (tug'ilgan yil/oy/kun → 3 bo'g'inli ism), 2026-12-03 reel ----
KNAME_TRIGGER = "tug'ilganingizda ismingiz"
_SUR = {"kim": "김", "li": "이", "lee": "이", "i": "이", "pak": "박", "park": "박", "choy": "최", "choi": "최", "chey": "최",
        "jong": "정", "jung": "정", "jeong": "정", "kang": "강", "gang": "강", "cho": "조", "jo": "조", "yun": "윤", "yoon": "윤",
        "jang": "장", "chang": "장", "im": "임", "lim": "임"}
_MID = {"so": "서", "seo": "서", "min": "민", "ji": "지", "ha": "하", "yu": "유", "su": "수", "ye": "예", "te": "태", "tae": "태",
        "do": "도", "che": "채", "chae": "채", "hyon": "현", "hyun": "현", "hyeon": "현", "xyon": "현", "na": "나"}
_END = {"jun": "준", "joon": "준", "yon": "연", "yeon": "연", "un": "은", "eun": "은", "yun": "윤", "jin": "진", "hi": "희",
        "hee": "희", "rin": "린", "xo": "호", "ho": "호", "von": "원", "won": "원", "bin": "빈"}
_ROM = {"김": "Kim", "이": "Li", "박": "Pak", "최": "Choy", "정": "Jong", "강": "Kang", "조": "Cho", "윤": "Yun", "장": "Jang", "임": "Im",
        "서": "So", "민": "Min", "지": "Ji", "하": "Ha", "유": "Yu", "수": "Su", "예": "Ye", "태": "Te", "도": "Do", "채": "Che",
        "현": "Hyon", "나": "Na", "준": "jun", "연": "yon", "은": "un", "진": "jin", "희": "hi", "린": "rin", "호": "xo", "원": "von", "빈": "bin"}
KNAME_TAILS = [
    "Chiroyli ism chiqdi! 🇰🇷 Talaffuzini Go Topic'da eshiting 🎧",
    "Zo'r chiqdi 😍 Endi koreyscha tanishtirish: «제 이름은 ...예요» 🇰🇷",
    "Juda chiroyli! ✨ Do'stingiznikini ham hisoblang 😉",
    "Ajoyib ism 🇰🇷 Hangulda shunday yoziladi!",
    "Vooy, dorama qahramonining ismi-ku! 😂🎬 Endi Seulga chipta olsangiz bo'ladi ✈️🇰🇷",
    "Bu ism bilan K-pop guruhga to'g'ridan-to'g'ri olishadi 🤣🎤 Do'stingizni belgilang, unikini ham topamiz 😏",
    "Ho'ri yo'lbarscha ham hayron qoldi 🐯😂 Juda chiroyli ism!",
    "Oppa/onni, tanishganimdan xursandman 😆🙇 Endi ilovada koreyscha salomlashishni o'rganing 🇰🇷",
]
# Ism topilmagan izohlar uchun kulgili javoblar (egasi buyrug'i 2026-12-04: har izohga javob).
KNAME_FALLBACK = [
    "Hehe 😂 Ismingizni topish uchun videoni to'xtating: yil, oy, kun bo'yicha 3 bo'g'inni izohga yozing 🐯🇰🇷",
    "Izohingiz Ho'rini kuldirib yubordi 🤣🐯 Videoni pauza qilib, ismingizni toping, keyin bizga yozing!",
    "Voy, rahmat! 😆💜 Koreyscha ismingiz nima chiqdi? Yozing, Hangulda yozib beramiz 🇰🇷",
    "Hahaha 😂 Do'stlaringizni ham belgilang, kimning ismi eng kulgili chiqarkan? 👀🇰🇷",
    "Koreyada bo'lganingizda shu izoh bilan mashhur bo'lardingiz 🤣🎬 Ismingizni ham yozib qo'ying!",
    "Ho'ri yo'lbarscha salom aytdi 🐯👋😄 Ismingizni topdingizmi? Kutyapmiz!",
    "Bu izohga eng yuqori ball 😂🔥 Endi videodan koreyscha ismingizni topib yozing 🇰🇷",
    "Annyeong! 👋😆 안녕! Ismingizni izohga yozing, koreyschasini aytamiz 🇰🇷",
]


def _syll(words: list[str]) -> list[str] | None:
    """[familiya, bo'g'in, bo'g'in] → Hangul; «Pak Che Jun», «Pak Chejun», «Im Do-Yun»."""
    if len(words) == 2:  # «Pak Chejun» — ikkinchi so'zni ikkiga bo'lamiz
        w = words[1]
        for i in range(1, len(w)):
            if w[:i] in _MID and w[i:] in _END:
                words = [words[0], w[:i], w[i:]]
                break
    if len(words) != 3:
        return None
    a, b, c = words
    if a in _SUR and b in _MID and c in _END:
        return [_SUR[a], _MID[b], _END[c]]
    return None


def _rom3(h: str) -> str:
    return f"{_ROM[h[0]]} {_ROM[h[1]].capitalize()}{_ROM[h[2]].lower()}"


def kname_reply(text: str, rnd: random.Random | None = None) -> str:
    """Izohdagi koreyscha ismni (lotin yoki Hangul) ikkinchi yozuvi bilan qaytaradi. Topilmasa — bo'sh."""
    rnd = rnd or random
    t = text or ""
    hang = re.findall(r"[\uac00-\ud7a3]{3}", t)
    if hang and all(ch in _ROM for ch in hang[0]):
        h = hang[0]
        return f"{h} — {_rom3(h)} ✨\n{_tail(rnd)}"
    words = re.sub(r"[^a-z\s'-]", " ", t.lower().replace("-", " ")).split()
    got = _syll(words)
    if not got:
        return ""
    name = "".join(got)
    return f"{_rom3(name)} → {name} 🇰🇷\n{_tail(rnd)}"


def kname_fallback(text: str, rnd: random.Random | None = None) -> str:
    """Ism topilmagan izohga (emoji, «zo'r», savol) kulgili javob. Bo'sh izohga — bo'sh."""
    return fun_line(rnd) if (text or "").strip() else ""


def _tail(rnd: random.Random) -> str:
    return fun_line(rnd, cta=rnd.random() < 0.5)


def is_kname_post(caption: str) -> bool:
    return KNAME_TRIGGER in (caption or "").lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'")


def fast_reply(caption: str, text: str) -> str:
    """Tezkor (modelsiz) javob: ism postlari va viktorinalar. Bo'sh — bu izoh oddiy javob zanjiriga qoladi."""
    if is_kname_post(caption):
        return kname_reply(text) or kname_fallback(text)
    q = quiz_for(caption)
    if q:
        return quiz_reply(q, text)
    return reply_for(text) if is_trigger_post(caption) else ""


def fast_post(caption: str) -> bool:
    """Bu postning izohlariga tezkor (modelsiz) javob beriladimi."""
    return bool(quiz_for(caption) or is_trigger_post(caption) or is_kname_post(caption))


# ---- Har javob o'zgacha (egasi buyrug'i 2026-12-04): bo'laklardan yig'iladi, minglab xil birikma ----
_OPEN = ["Hahaha", "Voy-voy", "Ana xolos", "Uff", "Hehe", "Vooy", "Oho", "Wow", "Qoyil", "Ajoyib", "Ha-ha",
         "Yo'g'-e", "Ana endi", "Ooo", "Ey-ey", "Barakalla", "Zo'r-ku", "Bo'ldi-da", "Annyeong", "Daebak"]
_MID_FUN = ["Ho'ri yo'lbarscha kulib yubordi", "bu izoh K-dorama sahnasiga loyiq", "Seuldagi do'stlarimiz ham o'qib kulishdi",
            "izohingiz kunimizni yasadi", "shu izoh uchun alohida mukofot kerak", "K-pop guruh menejeri sizni qidiryapti",
            "Ho'ri dumini likillatib o'tiribdi", "biz ham xuddi shunday deb o'ylagandik", "bunaqa izohni kutmagandik",
            "kimchi yeyayotgan Ho'ri ham to'xtab qoldi", "izohingizni ramkaga solib qo'yamiz", "admin stuldan yiqilib tushdi",
            "bu izoh trendga chiqadi", "Koreyada bunga «daebak» deyishadi", "Ho'ri izohingizni do'stlariga ko'rsatyapti",
            "bu izohni o'qib choyimiz sovib qoldi", "izohingiz energiyasi bizga ham yuqdi", "sizda haqiqiy dorama ruhi bor",
            "Ho'ri sizga yurakcha yubordi", "bu izohdan keyin biz ham koreyscha gapirib yubordik"]
_CTA = ["Do'stingizni belgilang, uniki nima chiqarkan?", "Koreyscha ismingizni ham yozib qo'ying!",
        "Videoni pauza qilib, ismingizni toping!", "Ilovadagi O'yinlarni sinab ko'rdingizmi? U yerda 2x XP!",
        "Turnirda sizni kutyapmiz!", "Keyingi videoda ham shunday izoh kutamiz!", "Yana nima deysiz? Yozing!",
        "Ismingizni Hangulda yozib beraylikmi?", "Qaysi dorama sizga yoqadi? Yozing!", "Koreyscha «salom» deb yozing, ko'ramiz!",
        "Do'stingiz bilan bellashing, kim tezroq topadi?", "Eng kulgili ism kimniki chiqarkan?",
        "Ho'ri bilan koreyschani o'rganamizmi?", "Bitta koreyscha so'z yozing, tarjima qilamiz!", "Sizga qaysi K-pop qo'shiq yoqadi?"]
_EMO = ["😂", "🤣", "😆", "😄", "😹", "🐯", "🔥", "💜", "🇰🇷", "✨", "🙈", "😎", "🥳", "🤩", "😜", "🎬", "🎤", "👏", "🫶", "💥"]
_used: set[str] = set()


def _emo(rnd: random.Random, n: int) -> str:
    return "".join(rnd.sample(_EMO, n))


def fun_line(rnd: random.Random | None = None, cta: bool = True) -> str:
    """Kulgili, har safar boshqacha qator: ochilish + hazil + (taklif) + smayliklar. Takror chiqmaydi."""
    rnd = rnd or random
    for _ in range(30):
        line = f"{rnd.choice(_OPEN)} {_emo(rnd, rnd.randint(1, 2))} {rnd.choice(_MID_FUN).capitalize()}! {_emo(rnd, 1)}"
        if cta:
            line += f" {rnd.choice(_CTA)} {_emo(rnd, rnd.randint(1, 2))}"
        if line not in _used:
            break
    _used.add(line)
    return line
