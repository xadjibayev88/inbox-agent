"""Ismni koreyscha (Hangul) yozish — «Ismingizni izohga yozing, koreyschasini yozib beramiz» postlari uchun.

Egasi buyrug'i (2026-12-03): shu postdagi har bir izohga ism(lar)ning koreyscha yozilishi bilan javob beriladi.
LLM ishlatilmaydi: qoidaga asoslangan, koreys tilidagi chet so'zlar yozilishi (외래어 표기) uslubida.
Malika → 말리카, Aziz → 아지즈, Dilnoza → 딜노자, Jasur → 자수르, Islom → 이슬롬.
"""
from __future__ import annotations

import random
import re

from . import variety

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




_NAME_FORMS = ["{n} → {h}", "{n} — {h}", "{h} = {n}", "{n}: {h} 🇰🇷", "Mana: {n} → {h}", "{n} koreyschada {h}", "«{n}» shunday yoziladi: {h}", "{h} ({n})"]


def reply_for(text: str, rnd: random.Random | None = None) -> str:
    """Izoh matni uchun tayyor javob yoki bo'sh qator."""
    names = extract_names(text)
    pairs = [(n, to_hangul(n)) for n in names]
    pairs = [(n, h) for n, h in pairs if h]
    if not pairs:
        return ""
    form = variety.pick("name", _NAME_FORMS, rnd)
    body = "\n".join(form.format(n=n, h=h) for n, h in pairs)
    return f"{body}\n{fun_line(rnd, cta=False, tail=True)}"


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
    t = (text or "").strip()
    if not t or "?" in t:  # savolga hazil emas, javob kerak — asosiy inbox (model) yozadi
        return ""
    return fun_line(rnd, text=t)


def _tail(rnd: random.Random) -> str:
    return fun_line(rnd, cta=rnd.random() < 0.3, tail=True)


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


# ---- Har javob o'zgacha (egasi buyrug'i 2026-12-04, 2026-12-22): butun gaplar banki + model yozgan gaplar (variety.py) ----
# Avval har javob «Undov + hazil + undov» qolipida edi va 20 ta hazil aylanib turardi — hammasi bir xil ko'rinardi.
_FUN = [
    "Ho'ri buni o'qib dumini likillatib yubordi 🐯", "Shu izoh doramaga sahna bo'lsa arziydi 🎬", "O'qib choyimiz sovib qoldi 😂",
    "Bunaqasini kutmagandik, rostini aytsak 😄", "Admin stuldan yiqilib tushdi 🤣", "Izohingizni ramkaga solib qo'ysak bo'ladi",
    "Ho'ri kimchisini tashlab, o'qishga keldi 🐯", "Kayfiyatimizni ko'tarib qo'ydingiz 💜", "Seulda ham shunaqa hazilkashlar yetishmaydi",
    "Dorama qahramoni ham sizchalik gapirolmasdi 😎", "Ofisda ovoz chiqarib o'qidik 😆", "Shu energiya darsga ham yetsin 🔥",
    "Kun boshidan beri eng yoqqan izohimiz shu", "Ho'ri do'stlariga ko'rsatib yuribdi 😹", "Sizda aktyorlik bor ekan 🎤",
    "Buni ikki marta o'qidik ✨", "Kulib turib yozyapmiz, xato bo'lsa uzr 🙈", "Mana buni izoh desa bo'ladi 👏",
    "K-pop menejerlari sizni hali topmagan ekan-da 🎤", "Ramyon qaynaguncha javob yozib ulgurdik 🍜",
    "Xuddi eski do'st yozgandek bo'ldi 🫶", "Ho'ri tan oldi: bu safar siz yutdingiz 🐯", "Izohlar bo'limi sizsiz zerikarli bo'lardi",
    "Biz ham aynan shuni o'ylab turgandik 😄", "Hanbok kiyib o'qishga arziydigan izoh 😌", "Shunaqa odamlar bor joyda til tez o'rganiladi",
    "Bitta izoh bilan kunimiz yorishdi ☀️", "Ho'ri uyqudan turib ketdi 😂", "Yozganingiz uchun rahmat, chin ko'ngildan 💜",
    "Bugungi kulgu normasi bajarildi ✅", "Metroda o'qib, hamma qarab qoldi 🙈", "Ssenariy yozishni o'ylab ko'rmaganmisiz? 🎬",
    "Ohangini ham eshitgandek bo'ldik 🎧", "Kimdir bizga choy quyib bersin, o'tirib qoldik 😆", "Sizga alohida qarsak 👏",
    "Ho'ri buni daftariga ko'chirib oldi 📒",
]
_TAIL_NAME = [
    "Endi daftaringizning birinchi betiga yozib qo'ying ✍️", "Dorama titrida ko'rsak, tanib olamiz 🎬", "Bir marta qo'lda yozib ko'ring, esda qoladi",
    "Seulda tanishganda shunday yozib berasiz 😎", "Harflari kvadratga chiroyli joylashibdi ✨", "Telefoningizga nom qilib qo'ysangiz ham bo'ladi 📱",
    "Muhr qilib yasatsangiz ham yarashadi", "Ho'ri birinchi bo'lib yodlab oldi 🐯", "Do'stlaringizdan kim o'qiy olarkan? 👀",
    "Yozilishi sizga juda yarashibdi 💜", "Ovoz chiqarib o'qib ko'ring-chi 🎧", "Endi imzongizni ham shunday qo'yasiz ✍️",
    "Kofexonada stakanga shunday yozishadi ☕", "Oilangizdagilarnikini ham yozdirib oling", "Har bo'g'ini alohida katakcha, sezdingizmi?",
    "Shu yozuvni taniy olsangiz, hangulning yarmi tayyor 😉", "Rasm qilib saqlab qo'yishga arziydi 📸", "Chiroyli jaranglaydi, rost",
    "Ko'zgu oldida bir marta aytib ko'ring 😄", "Bu yozuv bilan albomga ham imzo chekasiz 🎤", "Bugun birovga ko'rsatib maqtaning 😌",
    "Chapdan o'ngga, keyin pastga qarab o'qiladi 👇", "Ism tayyor, endi salomlashishni o'rganamiz 🙌", "Ho'ri ham sizdek ism istab qoldi 😹",
]
_CTA = [
    "Do'stingizni belgilang, unikini ham ko'ramiz", "Sizga qaysi dorama yoqadi?", "Koreyschada birinchi o'rgangan so'zingiz qaysi edi?",
    "Koreyscha ismingiz nima chiqdi?", "Videoni to'xtatib, ismingizni topib yozing", "Turnirda ham ko'rishamizmi?",
    "O'yinlar bo'limini sinab ko'rdingizmi?", "Koreyschani nega o'rganyapsiz, qiziq 👀", "Qaysi K-pop guruhni eshitasiz?",
    "Kim bilan birga o'rganyapsiz?", "Seulga borsangiz, birinchi qayerga kirasiz?", "Bitta koreyscha so'z yozing-chi",
    "Hangulni o'qiy olasizmi yoki endi boshlayapsizmi?", "Koreys taomlaridan nimani yegansiz? 🍜", "Keyingi videoda nimani tushuntiraylik?",
    "Eng qiyin tuyulgan harf qaysi?",
]


def _kind(text: str) -> str:
    """Izoh turi — javob shunga mos ochiladi."""
    t = (text or "").lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'")
    if re.search(r"\b(salom|assalom\w*|annyeong|annyong|привет|hello|hi)\b|안녕", t):
        return "salom"
    if re.search(r"rahmat|raxmat|спасибо|gomawo|감사|tashakkur", t):
        return "rahmat"
    if re.search(r"zo'r|zor|ajoyib|super|chiroyli|yoqdi|gap yo'q|qoyil|krasiv|класс", t):
        return "maqtov"
    if not re.search(r"\w", t):
        return "emoji"
    return "boshqa"


_OPEN = {
    "salom": ["Salom! 👋", "Assalomu alaykum!", "Va alaykum assalom 😊", "Salom-salom!", "Xush kelibsiz 🐯", "Salom, yaxshimisiz?"],
    "rahmat": ["Arzimaydi 😊", "Sizga ham rahmat 💜", "Doim xizmatingizdamiz", "Marhamat!", "Foydasi tegsa, xursandmiz", "Rahmat sizga!"],
    "maqtov": ["Yoqqanidan xursandmiz 💜", "Voy, rahmat!", "Shu gap uchun rahmat 🙌", "Iltifotingiz uchun rahmat", "Uyaltirib qo'ydingiz 🙈",
               "Eshitish yoqimli 😊"],
    "emoji": ["Tushundik 😄", "Gap yo'q 😂", "So'zsiz ham tushunarli 😌", "Bizdan ham shu 💜", "Kayfiyat zo'r ekan 🔥", "Birga birga 😆"],
}


def fun_line(rnd: random.Random | None = None, cta: bool = True, text: str = "", tail: bool = False) -> str:
    """Izohga mos, har safar boshqacha qator. tail — ism tarjimasidan keyin qo'shiladigan gap."""
    kind = _kind(text) if text else "boshqa"
    parts = [variety.pick(f"open:{kind}", _OPEN[kind], rnd)] if kind in _OPEN else []
    if tail:
        parts.append(variety.line("tail", _TAIL_NAME, rnd))
    elif not parts or not cta:
        parts.append(variety.line("fun", _FUN, rnd))
    if cta:
        parts.append(variety.pick("cta", _CTA, rnd))
    out = ""
    for p in parts:  # gaplar orasida tinish belgisi bo'lsin
        out += ("" if not out else " " if not out[-1].isalnum() else ". ") + p
    return out
