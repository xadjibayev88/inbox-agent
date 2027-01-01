"""kino.json tekshiruvchisi va ovoz nuqtalari: python3 office/kino/tekshir.py <JOB> [--faqat]
Xato bo'lsa — ro'yxat va chiqish kodi 1. Toza bo'lsa cues.json ni o'zi yozadi (--faqat: yozmaydi)."""
import json
import random
import re
import sys
import zlib
from pathlib import Path

KINO = Path(__file__).resolve().parent
ROOT = KINO.parent.parent
ILOVA = {"gotopic": ["KinoU", "KinoK", "KinoO"], "voila": ["KinoU", "KinoO"], "safar": ["KinoP", "KinoJ", "KinoO"], "apexory": ["KinoU", "KinoO"]}
MUHIT = ("studio", "tun", "osmon")
TUR = {  # tur: (majburiy maydonlar, eng kam davomiyligi)
    "sarlavha": (("matn",), 1.6), "soz": (("xorij", "mano"), 2.6), "savol": (("savol", "javoblar", "togri"), 3.4), "royxat": (("qatorlar",), 2.6),
    "telefon": (("rasm",), 2.4), "raqam": (("son",), 2.0), "izoh": (("matn", "misol"), 2.6), "buyum": (("nom", "matn"), 2.0), "sham": (("matn",), 2.8), "logo": ((), 2.2),
    "yol": (("nuqtalar",), 3.4), "dasta": (("kartalar",), 3.4), "yigil": (("rasm", "sozlar"), 3.6), "kayfiyat": (("holatlar",), 3.2)}
YANGI = ("yol", "dasta", "yigil", "kayfiyat")  # egasi 2027-01-01: har videoda kamida bittasi
OBHAVO = ("kun", "yomgir", "shom", "tun")
BUYUM = "olov tanga chaqmoq baliq soyabon kubok nishon quloqchin kitob film yulduz qalqon belgi medal suhbat kompas taqvim harf sovga".split()
CHEGARA = {"sarlavha.matn": 34, "sarlavha.ost": 40, "soz.xorij": 16, "soz.oqilish": 22, "soz.mano": 26, "soz.izoh": 44, "savol.savol": 40, "savol.javoblar": 16, "royxat.matn": 30,
           "royxat.xorij": 16, "royxat.mano": 18, "telefon.matn": 32, "telefon.chip": 18, "raqam.izoh": 36, "izoh.matn": 34, "izoh.misol": 22, "izoh.javob": 22, "buyum.matn": 28, "buyum.ost": 34,
           "sham.matn": 30, "logo.shior": 42,
           "yol.matn": 30, "yol.nuqta": 18, "dasta.matn": 30, "dasta.kartalar": 18, "yigil.matn": 32, "yigil.sozlar": 12, "kayfiyat.matn": 30, "kayfiyat.holat": 30}
SFX = {"otish": ["whoosh/swoosh-010-352856.mp3", "whoosh/swoosh-014-383768.mp3", "whoosh/swoosh-015-383769.mp3", "whoosh/swoosh-06-351021.mp3", "whoosh/swoosh-2-359826.mp3", "whoosh/universfield-swoosh-023-454830.mp3", "whoosh/simple-whoosh-382724.mp3"],
       "ochil": ["click/flipcard-91468.mp3", "scifi/sci-fi-sfx-4-350829.mp3", "pop/creatorshome-sharp-pop-328170.mp3"], "togri": ["success/success-340660.mp3", "success/sfx-acceptation-363730.mp3"],
       "pop": ["pop/pop-2-269283.mp3", "pop/bubble-254777.mp3", "pop/soft-pop-sfx-433612.mp3", "pop/creatorshome-plop-333525.mp3", "pop/ui-pop-up-2-197887.mp3", "pop/soft-subtle-ui-pop-sfx-348820.mp3"],
       "bos": ["click/confirm-tap-394001.mp3", "click/mouse-click-290204.mp3"], "yoz": ["typing/interface-digital-de-texto-text-digital-interface-218128.mp3"], "nur": ["scifi/benkirb-shine-1-268902.mp3"],
       "xabar": ["notify/happy-message-ping-351298.mp3", "notify/new-notification-012-363675.mp3"], "boshi": ["whoosh/quick-double-swish-sfx-230502.mp3", "scifi/sci-fi-sfx-7-350834.mp3", "whoosh/woosh-230554.mp3"]}
MUSIQA, MUSIQA_BOSHI = "music/nightfall-future-bass-music-228100.mp3", [18.67, 23.5, 28.33, 95.95, 100.78, 105.61, 110.44]


def qamrov(app: str) -> set[int]:
    q = json.loads((KINO / "shrift/qamrov.json").read_text())
    return {c for sh in ILOVA[app] for a, z in q[sh] for c in range(a, z + 1)}


def matnlar(s: dict) -> list[tuple[str, str]]:
    """Sahnadagi hamma yozuv: (maydon, matn)."""
    t, o = s.get("tur", ""), []
    for k, v in s.items():
        if k in ("tur", "rasm", "usul", "nom", "belgi"):
            continue
        for x in v if isinstance(v, list) else [v]:
            if isinstance(x, str):
                o.append((f"{t}.{k}", x))
            elif isinstance(x, dict):
                o += [(f"{t}.{ {'chip': 'chip', 'nuqtalar': 'nuqta', 'holatlar': 'holat'}.get(k, z)}", y) for z, y in x.items() if isinstance(y, str) and z not in ("f", "tur", "ob")]
    return o


def tekshir(job: Path) -> tuple[dict, list[str]]:
    x: list[str] = []
    try:
        S = json.loads((job / "kino.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return {}, [f"kino.json o'qilmadi: {e}"]
    app, D, q = S.get("app"), S.get("duration", 0), S.get("sahnalar") or []
    if app not in ILOVA:
        return S, [f"app noto'g'ri: {app} (bor: {', '.join(ILOVA)})"]
    if S.get("muhit", "studio") not in MUHIT:
        x.append(f"muhit noto'g'ri: {S.get('muhit')} (bor: {', '.join(MUHIT)})")
    if not isinstance(D, (int, float)) or not 12 <= D <= 60:
        x.append(f"duration 12–60 s bo'lsin (hozir {D})")
    if len(q) < 4:
        x.append("kamida 4 sahna kerak")
    if q and q[0].get("t") != 0:
        x.append("birinchi sahna t=0 dan boshlansin")
    if q and q[-1].get("tur") != "logo":
        x.append("oxirgi sahna «logo» bo'lsin")
    if len({s.get("tur") for s in q}) < min(4, len(q)):
        x.append("sahna turlari bir xil: kamida 4 xil tur ishlating")
    bor, gap = qamrov(app), {0x27, 0x60, 0xB4, 0x02BC, 0x2018, 0x2019, 0x02BB, 0x2A, 0x0A, 0x20}
    for i, s in enumerate(q):
        n, t = f"{i + 1}-sahna ({s.get('tur')}, {s.get('t')} s)", s.get("t")
        if s.get("tur") not in TUR:
            x.append(f"{n}: tur noma'lum (bor: {', '.join(TUR)})")
            continue
        maydon, kam = TUR[s["tur"]]
        x += [f"{n}: «{k}» yo'q" for k in maydon if s.get(k) in (None, "", [])]
        z = q[i + 1].get("t", D) if i + 1 < len(q) else D
        if not isinstance(t, (int, float)) or z <= t:
            x.append(f"{n}: vaqt tartibi buzilgan")
            continue
        soz = sum(len(m.split()) for _, m in matnlar(s))
        kerak = max(kam, 0.7 + soz * 0.3)
        if z - t < kerak - 0.05:
            x.append(f"{n}: {z - t:.1f} s kam, o'qib ulgurish uchun {kerak:.1f} s kerak (yoki matnni qisqartiring)")
        for k, m in matnlar(s):
            u = len(re.sub(r"[*\n]", "", m))
            kop = 24 if k == "royxat.xorij" and not any(w.get("mano") for w in s["qatorlar"]) else CHEGARA.get(k, 999)
            if u > kop:
                x.append(f"{n}: {k} uzun ({u} belgi, ko'pi {kop}): {m}")
            yoq = sorted({c for c in m if ord(c) not in bor | gap and ord(c) < 0x1F000 and ord(c) not in (0xFE0F, 0x200D)})
            if yoq:
                x.append(f"{n}: shriftda yo'q belgi {' '.join(yoq)} ({m})")
            if m.count("*") % 2:
                x.append(f"{n}: *urg'u* yulduzchasi juft emas ({m})")
        if s["tur"] == "savol" and (not 2 <= len(s.get("javoblar", [])) <= 4 or not 0 <= s.get("togri", -1) < len(s.get("javoblar", []))):
            x.append(f"{n}: javoblar 2–4 ta, togri esa 0 dan sanalgan raqam bo'lsin")
        if s["tur"] == "buyum" and s.get("nom") not in BUYUM:
            x.append(f"{n}: buyum yo'q: {s.get('nom')} (bor: {', '.join(BUYUM)})")
        for k in ("ochil", "yoz", "javob_t"):
            if k in s and not t <= s[k] < z:
                x.append(f"{n}: {k}={s[k]} sahna vaqtidan tashqarida ({t}–{z})")
        for k, a, b in (("nuqtalar", 2, 4), ("kartalar", 3, 5), ("sozlar", 3, 6), ("holatlar", 2, 4)):
            if k in s and not a <= len(s[k]) <= b:
                x.append(f"{n}: {k} {a}–{b} ta bo'lsin")
        x += [f"{n}: ob noto'g'ri: {h.get('ob')} (bor: {', '.join(OBHAVO)})" for h in s.get("holatlar", []) if h.get("ob") not in OBHAVO]
        if s["tur"] == "dasta" and not 0 <= s.get("tanla", 0) < len(s.get("kartalar", [])):
            x.append(f"{n}: tanla 0 dan sanalgan karta raqami bo'lsin")
        if s["tur"] in ("telefon", "yigil"):
            r = s.get("rasm")
            for f in [y if isinstance(y, str) else y.get("f", "") for y in (r if isinstance(r, list) else [r])]:
                if not ((job / f).is_file() or (ROOT / f).is_file()):
                    x.append(f"{n}: rasm topilmadi: {f} (tayyorlari: office/kino/ekran/{app}/)")
    if app == "apexory" and "xavf" not in ((job / "caption.txt").read_text(encoding="utf-8") if (job / "caption.txt").exists() else "xavf").lower():
        x.append("caption.txt: xavf ogohlantirishi yo'q")
    x += oxshash(job, S)
    return S, x


def oxshash(job: Path, S: dict) -> list[str]:
    """Shu ilovaning oxirgi 3 videosiga o'xshab qolmasin (egasi: «videolar bir xil chiqyapti»)."""
    tur, x = [s.get("tur") for s in S.get("sahnalar", [])], []
    oldin = [p for p in sorted(ROOT.glob("office/jobs/*/kino.json"), reverse=True) if p.parent.resolve() != job.resolve()]
    bir = [o for p in oldin if (o := json.loads(p.read_text(encoding="utf-8"))).get("app") == S.get("app")][:3]
    if bir and bir[0].get("muhit", "studio") == S.get("muhit", "studio"):
        x.append(f"oxirgi video ham «{S.get('muhit', 'studio')}» muhitida edi: boshqasini tanlang ({', '.join(m for m in MUHIT if m != S.get('muhit', 'studio'))})")
    for o in bir:
        t = [s.get("tur") for s in o.get("sahnalar", [])]
        if t == tur or t[:3] == tur[:3]:
            x.append(f"sahnalar tartibi oldingi videoniki bilan bir xil ({' → '.join(tur[:4])}…): tartibni o'zgartiring")
            break
    return x


def usul(job: Path, S: dict) -> list[str]:
    """Egasi 2027-01-01: har videoda yangi usullardan kamida bittasi bo'lsin va oldingi videodagisi takrorlanmasin."""
    bor = [s.get("tur") for s in S.get("sahnalar", []) if s.get("tur") in YANGI]
    if not bor:
        return [f"yangi usul yo'q: kamida bitta sahna {', '.join(YANGI)} dan bo'lsin (QOLLANMA.md)"]
    oldin = [p for p in sorted(ROOT.glob("office/jobs/*/kino.json"), reverse=True) if p.parent.resolve() != job.resolve()]
    for p in oldin:
        o = json.loads(p.read_text(encoding="utf-8"))
        if o.get("app") == S.get("app"):
            eski = {s.get("tur") for s in o.get("sahnalar", []) if s.get("tur") in YANGI}
            return [f"oldingi videoda ham «{', '.join(sorted(eski))}» bor edi: boshqa yangi usulni tanlang"] if eski and set(bor) <= eski else []
    return []


def ovoz(S: dict, ovozli: bool) -> dict:
    """Harakat nuqtalariga mos tovushlar. Tanlov urug'ga bog'liq: har video boshqacha eshitiladi."""
    r, c = random.Random(S.get("urug", 0) or zlib.crc32(json.dumps(S, sort_keys=True).encode())), []
    kun = {k: r.sample(v, len(v)) for k, v in SFX.items()}
    ol = lambda k, i=0: kun[k][i % len(kun[k])]
    q, D = S["sahnalar"], S["duration"]
    for i, s in enumerate(q):
        t, z = s["t"], q[i + 1]["t"] if i + 1 < len(q) else D
        c.append((max(0.02, t - 0.3), ol("boshi") if i == 0 else ol("otish", i), 0.5))
        oc = s.get("ochil", z - 1.2)
        if s["tur"] == "soz":
            c.append((oc, ol("ochil"), 0.6))
        elif s["tur"] == "savol":
            c += [(t + 0.15 + k * 0.09, ol("pop", k), 0.35) for k in range(len(s["javoblar"]))] + [(oc, ol("togri"), 0.6)]
        elif s["tur"] == "royxat":
            c += [(w.get("t", t + 0.6 + k * 1.1), ol("pop", k), 0.55) for k, w in enumerate(s["qatorlar"])]
        elif s["tur"] == "telefon":
            c += [((w.get("t") if isinstance(w, dict) else None) or t + 0.7 + k * 0.45, ol("pop", k + 1), 0.45) for k, w in enumerate(s.get("chip", []))] + [(b["t"], ol("bos"), 0.7) for b in s.get("bos", [])]
        elif s["tur"] == "raqam":
            c.append((t + min(1.7, max(0.9, (z - t) * 0.6)) * 0.7, ol("nur"), 0.4))
        elif s["tur"] == "izoh":
            a = s.get("yoz", t + 0.55)
            c.append((a, ol("yoz"), 0.45))
            if s.get("javob"):
                c.append((s.get("javob_t", a + max(0.7, len(s["misol"]) * 0.055) + 0.45), ol("xabar"), 0.55))
        elif s["tur"] == "sham":
            c += [(d.get("t", t + 0.9 + k * 0.35), ol("pop", k), 0.45) for k, d in enumerate(s.get("darajalar", []))]
        elif s["tur"] == "yol":
            m, b = s["nuqtalar"], s["nuqtalar"][-1].get("t", max(t + 1.25, z - 1.3))
            c += [(w.get("t", t + 0.45 + (b - t - 0.45) * k / (len(m) - 1)), ol("togri") if k == len(m) - 1 else ol("pop", k), 0.5) for k, w in enumerate(m)]
        elif s["tur"] == "dasta":
            oc = s.get("ochil", z - 1.5)
            c += [(t + 0.25, ol("ochil", 1), 0.45), (oc, ol("otish", i + 2), 0.45), (oc + 0.62, ol("togri"), 0.55)]
        elif s["tur"] == "yigil":
            m = s["sozlar"]
            c += [(t + 1.9 + k * max(0.2, min(0.42, (z - t - 2.6) / len(m))) + 0.5, ol("pop", k), 0.45) for k in range(len(m))]
        elif s["tur"] == "kayfiyat":
            m = s["holatlar"]
            c += [(w.get("t", t + k * (z - t) / len(m)), ol("ochil", k), 0.5) for k, w in enumerate(m) if k]
        elif s["tur"] in ("logo", "buyum"):
            c.append((t + 0.1, ol("nur") if s["tur"] == "logo" else ol("ochil", 1), 0.45))
    k = 1 if ovozli else 1.35
    return {"duration": D, "music": MUSIQA, "music_ss": r.choice(MUSIQA_BOSHI), "music_gain": 0.16 if ovozli else 0.4,
            "cues": [{"t": round(a, 2), "sfx": f, "gain": round(g * k, 2)} for a, f, g in sorted(c) if a < D - 0.1]}


def main() -> int:
    job = Path(sys.argv[1])
    S, x = tekshir(job)
    if S.get("sahnalar"):
        x += usul(job, S)
    if x:
        print(f"kino.json: {len(x)} ta xato", *(f"- {i}" for i in x), sep="\n")
        return 1
    if "--faqat" not in sys.argv:
        (job / "cues.json").write_text(json.dumps(ovoz(S, (job / "voice.mp3").exists()), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"kino.json toza: {len(S['sahnalar'])} sahna, {S['duration']} s, muhit {S.get('muhit', 'studio')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
