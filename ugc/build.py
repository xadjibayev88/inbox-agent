"""Rejadan (work/ugc/plan.json) reel yasaydi.

python -m ugc.build check            — rejani tekshiradi (xatolar ro'yxati; xato bo'lsa chiqish kodi 1)
python -m ugc.build sheet [n …]      — har reel uchun kontakt varag'i va muqova: out/<n>-sheet.jpg
python -m ugc.build final [n …]      — tayyor mp4 + muqova + texnik nazorat (out/qc.json)
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

from . import vec
from .prep import ROOT, SRC, WORK

F, HALF, END, COUNT = 30, 8, 45, 39      # 112,5 BPM: yarim zarb = 8 kadr; yakuniy karta 1,5 s
OUT, PLAN = WORK / "out", WORK / "plan.json"
PROPS = {"heart", "book", "clock", "slipper", "plov", "cash", "badge", "calendar", "cross", "check"}
FX = {"hit": 1, "bleep": 2, "drop": 1, "win": 1, "shine": 1, "prop": 1, "out": 1, "throw": 1, "break": 1, "stamp": 1, "unstamp": 1, "sfx": 1, "stat": 1}
CUTS = ("hard", "whip", "mask", "zoom")
SFX = {p.stem for p in (Path(__file__).parent / "sfx").glob("*-*.mp3") if re.match(r"(mem|texno|otish|kino|asmr)-", p.stem)} | {"kino-zarba", "kino-riser"}
SWEAR = re.compile(r"\b(fuck\w*|motherf\w*|shit\w*|bitch\w*|cunt|dick|asshole|bastard|blya\w*|blyat\w*|suka|pizd\w*|xuy\w*|huy\w*|ebat\w*|yeban\w*|pidor\w*|gandon\w*|jalab\w*|qo'toq\w*|qotoq\w*|am+ingni|onangni|sik\w{2,}|suicide|o'zingni o'ldir)\b", re.I)
MILD = re.compile(r"\b(ahmoq|tentak|jinni|idiot|stupid|dumb)\b", re.I)
words = lambda s: [w for w in re.sub(r"[*#~«»]", " ", s).split() if re.search(r"\w", w)]   # noqa: E731


def spans(c: dict) -> list:
    return [s for s in c.get("segs", [])]


def check(P: dict, J: dict) -> tuple[list[str], list[str]]:
    """(xatolar, ogohlantirishlar). Xato bilan render qilinmaydi."""
    E, W = [], []
    R = P.get("reels") or []
    if not 1 <= len(R) <= 6:
        E.append(f"reellar soni {len(R)} — 1 dan 6 gacha bo'lsin")
    allw = [w for t in J["segs"] for w in t["words"]]
    used = []
    for n, r in enumerate(R, 1):
        e = lambda m: E.append(f"reel {n}: {m}")       # noqa: B023, E731
        w_ = lambda m: W.append(f"reel {n}: {m}")      # noqa: B023, E731
        if not re.fullmatch(r"[a-z0-9-]{3,40}", r.get("slug", "")):
            e("slug kichik lotin harf va chiziqcha bilan bo'lsin (masalan ai-ona)")
        hk = r.get("hook") or []
        if len(hk) != 2 or not all(words(h) for h in hk):
            e("hook aynan 2 qator bo'lsin")
        elif sum(len(words(h)) for h in hk) > 5 or max(len(re.sub(r"\*", "", h)) for h in hk) > 17:
            e("hook ≤5 so'z va har qatori ≤17 belgi bo'lsin")
        if not any("*" in h for h in hk):
            w_("hookda *urg'uli* so'z yo'q")
        for p in r.get("hook_props", []):
            if (p["n"] if isinstance(p, dict) else p) not in PROPS:
                e(f"noma'lum buyum: {p}. Borlari: {', '.join(sorted(PROPS))}")
        C = r.get("clips") or []
        if not C or C[0].get("who") == "count":
            e("birinchi klip gap bo'lishi kerak")
            continue
        me, sp, mild = 0.0, [], set()
        for ci, c in enumerate(C, 1):
            who = c.get("who")
            if who == "count":
                continue
            if who not in ("me", "ai"):
                e(f"klip {ci}: who = me | ai | count")
                continue
            S = spans(c)
            if not S or any(len(x) != 2 or x[1] - x[0] < .3 for x in S) or any(b[0] < a[1] - .001 for a, b in zip(S, S[1:])):
                e(f"klip {ci}: segs — o'sib boruvchi [boshi, oxiri], har biri ≥0.3 s")
                continue
            if S[0][0] < .1 or S[-1][1] > J["dur"] - .1:
                e(f"klip {ci}: vaqt video chegarasidan tashqarida")
            for s, t in S:
                for w, a, b, cf in allw:      # so'z o'rtasidan kesilmasin
                    if cf >= .3 and b - a > .12:
                        for x in (s, t):
                            if a + .07 < x < b - .07:
                                e(f"klip {ci}: {x:.2f} s «{w}» so'zining o'rtasidan kesadi ({a:.2f}–{b:.2f}); {a - .03:.2f} yoki {b + .03:.2f} ni oling")
                sp.append((s, t))
                if who == "me":
                    me += t - s
            if c.get("cut", "hard") not in CUTS:
                e(f"klip {ci}: cut = {' | '.join(CUTS)}")
            inside = lambda x: any(s - .05 <= x <= t + .05 for s, t in S)     # noqa: B023, E731
            last = -1.0
            for cap in c.get("caps", []):
                if len(cap) != 2 or not isinstance(cap[1], (int, float)):
                    e(f"klip {ci}: titr [\"MATN\", vaqt] bo'lsin")
                    continue
                if not inside(cap[1]):
                    e(f"klip {ci}: «{cap[0]}» vaqti {cap[1]} klip ichida emas")
                if cap[1] <= last:
                    e(f"klip {ci}: titrlar vaqti o'sib borsin")
                last = cap[1]
                if re.search(r"[а-яё]", cap[0], re.I):
                    e(f"klip {ci}: titr lotin yozuvida bo'lsin")
                if len(words(cap[0])) > (6 if cap[0].startswith("~") else 5):
                    e(f"klip {ci}: «{cap[0]}» 5 so'zdan uzun — bo'ling")
            for x in c.get("fx", []):
                if x[0] not in FX:
                    e(f"klip {ci}: noma'lum effekt {x[0]}. Borlari: {', '.join(FX)}")
                elif not inside(x[1]):
                    e(f"klip {ci}: {x[0]} vaqti {x[1]} klip ichida emas")
                elif x[0] in ("prop", "out", "throw", "break") and (len(x) < 3 or x[2] not in PROPS):
                    e(f"klip {ci}: {x[0]} uchun buyum nomi kerak: [\"{x[0]}\", vaqt, \"nom\"]")
                elif x[0] == "bleep" and (len(x) < 3 or not x[1] < x[2] < x[1] + 2.5):
                    e(f"klip {ci}: bleep [\"bleep\", boshi, oxiri]")
                elif x[0] == "sfx" and (len(x) < 3 or x[2] not in SFX):
                    e(f"klip {ci}: noma'lum ovoz. Borlari: {', '.join(sorted(SFX))}")
                elif x[0] == "stat" and (len(x) < 4 or not re.fullmatch(r"[+$]?\d[\d ]*([.,]\d+)?[%+x]?", str(x[2])) or len(x[3]) > 16):
                    e(f"klip {ci}: stat [\"stat\", vaqt, \"9.0\", \"IELTS BALL\"] — faqat videoda aytilgan raqam")
                elif x[0] == "stamp" and (len(x) < 3 or len(x[2]) > 14):
                    e(f"klip {ci}: stamp matni kerak (≤14 belgi)")
            BL = [(x[1], x[2]) for x in c.get("fx", []) if x[0] == "bleep" and len(x) > 2]
            for t in J["segs"]:
                hay = " ".join(z[0] for z in t["words"])
                for m in SWEAR.finditer(hay):
                    i = hay[:m.start()].count(" ")
                    for w, a, b, _ in t["words"][i:i + m.group().count(" ") + 1]:
                        if any(s < b and a < z for s, z in S) and not any(p <= a + .04 and q >= b - .04 for p, q in BL):
                            e(f"klip {ci}: so'kinish {a:.2f}–{b:.2f} s da ochiq qolgan — [\"bleep\", {a - .05:.2f}, {b + .06:.2f}] qo'shing yoki bu joyni oling")
                if MILD.search(hay) and any(s < t["e"] and t["s"] < z for s, z in S):
                    mild.add(ci)
            for cap in c.get("caps", []):
                if SWEAR.search(cap[0]):
                    e(f"klip {ci}: titrda so'kinish")
        if not sp:
            continue
        if mild:
            w_(f"haqoratli so'z bor (ahmoq/tentak/dumb kabi), kliplar: {', '.join(map(str, sorted(mild)))} — creata tekshiruvchisi rad etishi mumkin")
        if me < 1.5:
            e("yozuvchining o'z ovozi kamida 1.5 s bo'lsin (creata qoidasi)")
        try:
            T = timeline(r)
        except ValueError as x:
            e(str(x))
            continue
        d = T["total"] / F
        if not 11 <= d <= 45:
            e(f"uzunligi {d:.1f} s — 12–35 s bo'lsin")
        elif not 12 <= d <= 35:
            w_(f"uzunligi {d:.1f} s — 12–35 s yaxshiroq")
        if not .9 * F <= T["hookEnd"] <= (4 if r.get("hook_two_steps") else 3.4) * F:
            e(f"ilmoq sahnasi {T['hookEnd'] / F:.1f} s — 1–3.2 s bo'lsin (hook_end ni o'zgartiring)")
        pill = sum(c[2] for c in T["clips"] if c[0] != "count") - T["hookEnd"]
        if pill < 3 * F:
            e(f"goprep.gg yozuvi {pill / F:.1f} s ko'rinadi — kamida 3 s bo'lsin")
        txt = r.get("caption", "")
        for need, why in (("goprep.gg", "havola"), ("reklama", "«Reklama · GoPrep bilan hamkorlikda» qatori"), ("ielts", "IELTS mavzusi")):
            if need not in txt.lower():
                e(f"tavsifda {why} yo'q")
        if len(re.findall(r"#\w+", txt)) > 5:
            e("tavsifda ko'pi bilan 5 ta hashtag")
        if len(txt) > 900:
            e("tavsif 900 belgidan uzun")
        if SWEAR.search(txt):
            e("tavsifda so'kinish")
        said = " ".join(x[0] for c in C for x in c.get("caps", [])) + " ".join(hk)
        if "ielts" not in said.lower():
            w_("ekrandagi yozuvlarda IELTS so'zi yo'q — mavzu IELTS ekani ko'rinsin")
        tot = sum(b - a for a, b in sp)
        for k, q in used:
            o = sum(max(0, min(b, d_) - max(a, c_)) for a, b in sp for c_, d_ in q)
            if o > .5 * tot:
                e(f"{k}-reel bilan {o / tot:.0%} bir xil lavha — creata takroriy videoni olmaydi")
        used.append((n, sp))
    return E, W


def timeline(r: dict) -> dict:
    """Manba soniyalari → kadrlar. Kliplar yarim zarbga (8 kadr) yaxlitlanadi."""
    t = 0
    clips, caps, ev, aud, he = [], [], [], [], None
    for ci, c in enumerate(r["clips"]):
        who = c["who"]
        if who == "count":
            clips.append(["count", t, COUNT // HALF * HALF + HALF, clips[-1][3][-1:], "count"])
            clips[-1][3] = [[t, clips[-2][3][-1][1] + clips[-1][1] - clips[-2][3][-1][0]]]
            t += clips[-1][2]
            continue
        S, st, pre = spans(c), t, 2
        o, m = st + pre, []

        def at(x):
            q = st + pre                                        # noqa: B023
            for i, (s, e) in enumerate(S):                      # noqa: B023
                if x < e - 1e-6 or i == len(S) - 1:             # noqa: B023
                    return q + min(max(0, round((x - s) * F)), round((e - s) * F))
                q += round((e - s) * F)
        m.append([st, max(0, round(S[0][0] * F) - pre)])
        for s, e in S:
            if m[-1][1] + (o - m[-1][0]) != round(s * F):
                m.append([o, round(s * F)])
            aud.append([o / F, s, e, who])
            o += round((e - s) * F)
        o += int(max(0, min(20, c.get("tail", 10 if ci == len(r["clips"]) - 1 else 0))))
        dur = -(-(o - st) // HALF) * HALF
        C = [[x, max(st, at(y) - 1)] for x, y in c.get("caps", [])]
        for i, (x, y) in enumerate(C):
            caps.append([x, y, C[i + 1][1] if i + 1 < len(C) else st + dur, who])
        for x in c.get("fx", []):
            ev.append([x[0], at(x[1])] + ([at(x[2])] if x[0] == "bleep" else list(x[2:])))
        clips.append([who, st, dur, m, c.get("view", "auto")])
        if ci == 0:
            he = at(r["hook_end"]) if r.get("hook_end") else dur
        t = st + dur
    he = min(he, clips[0][2])
    # o'tishlar: har ikkinchi kesishda whip/mask navbat bilan, bir xil o'tish ketma-ket kelmaydi; "cut" bilan qo'lda tanlanadi
    whip = ["" if not i or "count" in (clips[i][0], clips[i - 1][0]) else r["clips"][i].get("cut") or ("hard", "whip", "hard", "mask")[(i - 1) % 4] for i in range(len(clips))]
    whip = ["" if x == "hard" else x for x in whip]
    props = [p if isinstance(p, dict) else {"n": p} for p in r.get("hook_props", [])][:2]
    return dict(hook=r["hook"], hookEnd=he, props=props, scarf=bool(r.get("scarf")), stamp=r.get("stamp"), two=bool(r.get("hook_two_steps")),
                mood=int(r.get("mood", 0)) % 5, clips=clips, whip=whip, caps=caps, ev=ev, aud=aud, end=t, total=t + END,
                hookSrc=round(r["hook_src"] * F) if r.get("hook_src") else clips[0][3][0][1])


# ——— kadrlar
_SEG = None


def cutout(frame: np.ndarray) -> np.ndarray | None:
    """Odamni fondan ajratadi (alfa 0–1). Model: u2net_human_seg, faqat maskotsiz videoda kerak."""
    global _SEG
    import onnxruntime as ort
    if _SEG is None:
        p = Path(os.environ.get("UGC_SEG") or Path.home() / ".cache" / "ugc" / "u2net_human_seg.onnx")
        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", p, "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net_human_seg.onnx"], check=True)
        o = ort.SessionOptions()
        o.intra_op_num_threads = 1                       # kadrlar parallel oqimlarda
        _SEG = ort.InferenceSession(str(p), o, providers=["CPUExecutionProvider"])
    h, w = frame.shape[:2]
    x = cv2.resize(frame[..., ::-1], (320, 320), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = ((x - (.485, .456, .406)) / (.229, .224, .225)).transpose(2, 0, 1)[None].astype(np.float32)
    a = _SEG.run(None, {_SEG.get_inputs()[0].name: x})[0][0, 0]
    q = min(1, 540 / w)
    a = cv2.resize((a - a.min()) / max(1e-6, a.max() - a.min()), (round(w * q), round(h * q)), interpolation=cv2.INTER_CUBIC)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8))
    if n > 1:                                            # faqat eng katta bo'lak — atrofdagi dog'lar olib tashlanadi
        a = a * cv2.dilate((lab == 1 + st[1:, cv2.CC_STAT_AREA].argmax()).astype(np.uint8), np.ones((9, 9)))
    a = cv2.resize(vec.ss(cv2.GaussianBlur(a, (0, 0), 1.4), .35, .65), (w, h), interpolation=cv2.INTER_LINEAR)
    return a if .06 < a.mean() < .8 else None


def head(a: np.ndarray) -> tuple[float, float]:
    """Bosh qayerda: markazi (x) va tepasi (y), 0–1."""
    y = int(np.argmax((a > .5).sum(1) > a.shape[1] * .02))
    b = a[y:y + max(2, a.shape[0] // 6)].sum(0)
    return float((b * np.arange(len(b))).sum() / b.sum() / len(b)), y / a.shape[0]


def grab(k0: int, n: int) -> list[np.ndarray]:
    J = json.loads((WORK / "transcript.json").read_text(encoding="utf-8"))
    return [f[..., ::-1] for f in vec.read(str(SRC), k0 / F, (k0 + n) / F, J["w"], J["h"])]


def plate(k0: int, n: int, size: tuple[int, int], tr: np.ndarray) -> tuple[np.ndarray, dict]:
    """Ekranning toza fotosurati: kadrlar Preppy bo'yicha tekislanib o'rtachalanadi (muar yo'qoladi), fon oqartiriladi, xira Preppy olinadi."""
    W, H, w0 = 860, 860, 436.0
    X = vec.read(str(SRC), k0 / F, (k0 + n) / F, *size)[::3][:40]
    T = tr[::3][:len(X)]
    acc = 0
    for f, (cx, bot, w) in zip(X, T):
        k = w0 / w
        M = np.float32([[k, 0, W / 2 - cx * k], [0, k, 566 - bot * k]])
        acc = acc + cv2.warpAffine(f.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    a = acc / len(X)
    a = (a + 1.3 * (a - cv2.GaussianBlur(a, (0, 0), 5))).clip(0, 255)
    s = a[::10, ::10].reshape(-1, 3)
    yy, xx = np.mgrid[0:H:10, 0:W:10]
    A = lambda x, y: np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)      # noqa: E731
    B = A((xx / W).ravel(), (yy / H).ravel())
    lum, sat = s.mean(1), s.max(1) - s.min(1)
    ok = (lum > np.percentile(lum, 45)) & (sat < 70)
    for _ in range(3):
        co = np.linalg.lstsq(B[ok], s[ok], rcond=None)[0]
        ok = (np.abs((s - B @ co).mean(1)) < 14) & (sat < 80)
        if ok.sum() < 200:
            raise ValueError("ekran foni topilmadi")
    y2, x2 = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = (A(x2 / W, y2 / H) @ co).clip(60, 255)
    im = (a / bg * np.array([250, 248, 252])).clip(0, 255).astype(np.uint8)
    im = cv2.bilateralFilter(im, 9, 22, 5)
    m = np.zeros((H, W), np.uint8)
    cv2.rectangle(m, (int(W / 2 - w0 * .60), int(566 - w0 * .98)), (int(W / 2 + w0 * .60), int(566 + w0 * .13)), 255, -1)
    ip = cv2.inpaint(cv2.resize(im, (W // 5, H // 5), interpolation=cv2.INTER_AREA), cv2.resize(m, (W // 5, H // 5), interpolation=cv2.INTER_NEAREST), 9, cv2.INPAINT_TELEA)
    ip = cv2.GaussianBlur(cv2.resize(ip, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 22).astype(np.float32)
    f = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 12)[..., None]
    im = im * (1 - f) + ip * f
    top = np.linspace(1.6, 0, 110).clip(0, 1)[:, None, None]              # ilovaning xira sarlavhasi o'rniga toza logo chiziladi
    im = im.astype(np.float32)
    im[:110] = im[:110] * (1 - top) + 251 * top
    im = np.vstack([np.full((90, W, 3), 255, np.float32), im])
    im[88:90] = (228, 226, 232)
    return im.clip(0, 255).astype(np.uint8)[..., ::-1], dict(cx=W / 2, bot=566 + 90, w=w0)


def assets(T: dict[str, dict]) -> None:
    """Har klipning kadrlarini tayyorlaydi va ko'rinishini hal qiladi: preppy | screen (Preppy bor) yoki cam (odam/ekran videosi)."""
    J = json.loads((WORK / "transcript.json").read_text(encoding="utf-8"))
    aw, ah = J.get("ai") or (J["w"], J["h"])                      # OBS kadri: Preppy alohida faylda (prep.split)
    psrc = WORK / "preppy.mp4" if J.get("duo") else SRC
    k = min(1, 368 / min(aw, ah))
    size = tuple(round(x * k / 2) * 2 for x in (aw, ah))
    fr, raw = WORK / "fr", WORK / "raw"
    fr.mkdir(exist_ok=True), raw.mkdir(exist_ok=True)
    db_f = WORK / "assets.json"
    db = json.loads(db_f.read_text()) if db_f.exists() else {}

    def mascot(a: int, n: int) -> bool:
        key = f"m{a}-{n}"
        if key not in db:
            r = J["mascot"] and vec.clip(str(psrc), a / F, (a + n) / F, size, str(fr))
            db[key] = bool(r)
            if r:
                np.save(WORK / f"{key}.npy", r["track"])
                h = [i for i in range(a, a + n) if (fr / f"{i:05d}.webp").exists()]
                for i in range(h[-1] + 1, a + n):               # klip video oxiridan o'tsa — oxirgi mimika turib qoladi
                    shutil.copy(fr / f"{h[-1]:05d}.webp", fr / f"{i:05d}.webp")
        return db[key]

    def frames(a: int, n: int) -> None:
        if all((raw / f"{i:05d}.jpg").exists() for i in range(a, a + n)):
            return
        got, b = [], a
        while not got:                                      # tasvir ovozdan oldin tugasa — oxirgi kadr turib qoladi
            got = [f.copy() for f in grab(b, n)]
            if not got:
                if b <= 0:
                    raise SystemExit("videodan kadr o'qilmadi")
                b = max(0, b - F)
        got = got[a - b:] or got[-1:]
        for i in range(n):
            cv2.imwrite(str(raw / f"{a + i:05d}.jpg"), got[min(i, len(got) - 1)], [cv2.IMWRITE_JPEG_QUALITY, 93])

    for name, t in T.items():
        need = []
        for c in t["clips"]:
            m = c[3]
            need.append([(m[i][1], (m[i + 1][0] if i + 1 < len(m) else c[1] + c[2]) - m[i][0] + 2) for i in range(len(m))])
        views = []
        for c, R in zip(t["clips"], need):
            want = c[4]
            ms = want != "cam" and not (J.get("duo") and c[0] == "me") and all(mascot(a, n) for a, n in R)
            if c[0] == "count":
                views.append(views[-1])
                if views[-1] == "cam":
                    [frames(a, n) for a, n in R]
                continue
            v = ("preppy" if c[0] == "ai" else "screen") if ms else "cam"
            if v == "screen":
                a, n = max(R, key=lambda x: x[1])
                key = f"p{a}-{n}"
                try:
                    if key not in db:
                        im, db[key] = plate(a, n, size, np.load(WORK / f"m{a}-{n}.npy"))
                        cv2.imwrite(str(WORK / f"{key}.jpg"), im[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 94])
                    t.setdefault("plates", {})[str(len(views))] = dict(db[key], f=f"{key}.jpg")
                except ValueError:
                    v = "preppy"
            if v == "cam":
                [frames(a, n) for a, n in R]
                a, n = R[0]
                key = f"h{a}"
                if key not in db:                       # odam (yoki Preppy) kadrda qayerda — kesish markazi
                    x = [head(q) for i in np.linspace(a, a + n - 1, 3).astype(int) if (q := cutout(cv2.imread(str(raw / f"{i:05d}.jpg")))) is not None]
                    db[key] = np.mean(x, 0).tolist() if x else [.5, .3]
                t.setdefault("head", {})[str(len(views))] = db[key]
            views.append(v)
        t["views"] = views
        # ilmoq: Preppy mimikasi yoki odamning kesib olingan surati
        hs, hn = t["hookSrc"], t["hookEnd"] + 3
        first = t["clips"][0][3][0][1]
        a = min(hs, int(J["dur"] * F) - hn - 2)
        t["hookSrc"] = a
        if J["mascot"] and not J.get("duo") and mascot(a, hn):
            t["hookView"] = "preppy"
        else:
            t["hookView"], t["hookSrc"] = "cut", (a := first)      # odam gapirayotganda lab harakati ovozga mos bo'lsin
            frames(a, hn)
            cut = WORK / "cut"
            cut.mkdir(exist_ok=True)

            def one(i: int) -> bool:
                p = cut / f"{i:05d}.webp"                             # noqa: B023
                if p.exists():
                    return True
                f = cv2.imread(str(raw / f"{i:05d}.jpg"))
                k = min(1, 1440 / f.shape[0])
                f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else f
                m = cutout(f)
                return m is not None and cv2.imwrite(str(p), np.dstack([f, m * 255]).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 88])
            if not one(a):                                            # birinchi kadr modelni ham yuklaydi
                t["hookView"] = "card"
            else:
                with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
                    if not all(ex.map(one, range(a + 1, a + hn))):
                        t["hookView"] = "card"
        db_f.write_text(json.dumps(db))
        print(f"{name}: {t['total'] / F:.1f} s, {'/'.join(views)}, ilmoq {t['hookView']}", flush=True)


# ——— buyruqlar
def load(sel: list[str]) -> tuple[dict, dict, dict]:
    P = json.loads(re.sub(r"[‘’ʻʼ`´]", "'", PLAN.read_text(encoding="utf-8")))
    J = json.loads((WORK / "transcript.json").read_text(encoding="utf-8"))
    E, W = check(P, J)
    for x in W:
        print("DIQQAT ·", x)
    if E:
        print("XATO:\n- " + "\n- ".join(E))
        raise SystemExit(1)
    T = {f"{n}-{r['slug']}": timeline(r) for n, r in enumerate(P["reels"], 1)}
    return P, J, {k: v for k, v in T.items() if not sel or k.split("-")[0] in sel}


def render(*a, pages: int = 1) -> str:
    env = dict(os.environ, UGC_WORK=str(WORK), UGC_PAGES=str(pages))
    r = subprocess.run(["node", str(ROOT / "ugc" / "render.mjs"), *map(str, a)], capture_output=True, text=True, env=env)
    if r.returncode or "XATO" in r.stdout:
        raise SystemExit("render: " + (r.stdout + r.stderr)[-1500:])
    return r.stdout.strip()


def qc(p: Path) -> dict:
    v = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)], capture_output=True, text=True).stdout)
    s = {x["codec_type"]: x for x in v["streams"]}
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-vf", "freezedetect=n=-52dB:d=0.7,blackdetect=d=0.1:pix_th=0.05", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    lu = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    pk = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    d = float(v["format"]["duration"])
    bad = []
    V = s["video"]
    if (V["codec_name"], V["width"], V["height"], V["pix_fmt"], V.get("color_range"), V.get("color_space")) != ("h264", 1080, 1920, "yuv420p", "tv", "bt709"):
        bad.append("video formati")
    if s["audio"]["codec_name"] != "aac":
        bad.append("ovoz formati")
    if not -16 < lu < -12.5 or pk > 0:
        bad.append(f"balandlik {lu} LUFS / {pk} dB")
    if "black_start" in log:
        bad.append("qora kadr")
    if log.count("freeze_start") > 1:
        bad.append("qotib qolgan kadr")
    if int(v["format"]["size"]) > 49e6:
        bad.append("49 MB dan katta")
    return dict(sec=round(d, 1), lufs=lu, peak=pk, mb=round(int(v["format"]["size"]) / 1e6, 1), bad=bad)


def main() -> int:
    cmd, sel = sys.argv[1], sys.argv[2:]
    P, J, T = load(sel)
    if cmd == "check":
        print("REJA JOYIDA:", ", ".join(f"{k} ({t['total'] / F:.1f} s)" for k, t in T.items()))
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    assets(T)
    (WORK / "timeline.json").write_text(json.dumps(T, ensure_ascii=False), encoding="utf-8")
    par = max(1, min(3, (os.cpu_count() or 4) - 1))
    if cmd == "sheet":
        with ThreadPoolExecutor(par) as p:
            list(p.map(lambda k: render(k, "sheet"), T))
        print("Kontakt varaqlari:", ", ".join(f"work/ugc/out/{k}-sheet.jpg" for k in T))
        return 0
    from .sound import make
    for k, t in T.items():
        print(make(k, t, SRC, WORK), flush=True)
    with ThreadPoolExecutor(par) as p:
        list(p.map(lambda k: render(k, "video", pages=max(1, round((os.cpu_count() or 4) / min(par, len(T))))), T))
        Q = dict(zip(T, p.map(lambda k: qc(OUT / f"{k}.mp4"), T)))
    (OUT / "qc.json").write_text(json.dumps(Q))
    for k, q in Q.items():
        print(k, q)
    return 1 if any(q["bad"] for q in Q.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
