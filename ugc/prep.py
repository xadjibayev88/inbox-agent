"""Videoni tahlil qiladi: python -m ugc.prep <video> [<video2> …] → work/ugc/{src.mp4, transcript.json, transcript.md, sheet.jpg}.

1) 30 kadr/s ga keltiradi (bir nechta bo'lak kelsa — ulaydi). 2) Jimlik bo'yicha gaplarga bo'ladi (Silero VAD).
3) Gaplarni matnga o'giradi: Gemini (o'zbekchani yaxshi eshitadi) → bo'lmasa shu yerdagi Whisper.
4) Har so'zning aniq vaqtini topadi (MMS forced alignment) — kesish va titrlar shunga tayanadi.
Jurnal public: gaplarning matni hech qachon print qilinmaydi.
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import requests

from . import vec

ROOT = Path(__file__).resolve().parent.parent
WORK = Path(os.environ.get("UGC_WORK") or ROOT / "work" / "ugc")
SRC = WORK / "src.mp4"
CYR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюяўқғҳ",
               "a b v g d e yo j z i y k l m n o p r s t u f x ts ch sh sh ' i  e yu ya o' q g' h".split(" ")))


def run(*a) -> subprocess.CompletedProcess:
    return subprocess.run([str(x) for x in a], capture_output=True, check=True)


def probe(p) -> dict:
    d = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p).stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    if not v:
        raise SystemExit("faylda video yo'q")
    rot = next((abs(int(x["rotation"])) for x in v.get("side_data_list", []) if "rotation" in x), 0)
    w, h = (v["height"], v["width"]) if rot in (90, 270) else (v["width"], v["height"])
    return dict(w=w, h=h, dur=float(d["format"]["duration"]), audio=any(s["codec_type"] == "audio" for s in d["streams"]),
                hdr=v.get("color_transfer") in ("smpte2084", "arib-std-b67"))


def normalise(files: list[str]) -> dict:
    P = [probe(f) for f in files]
    if not any(p["audio"] for p in P):
        raise SystemExit("videoda ovoz yo'q — lavhalarni gaplarga qarab tanlayman")
    k = min(1, 1920 / max(P[0]["w"], P[0]["h"]))
    w, h = (round(P[0][x] * k / 2) * 2 for x in ("w", "h"))
    parts = []
    for i, (f, p) in enumerate(zip(files, P)):
        tm = "zscale=t=linear:npl=100,tonemap=hable,zscale=t=bt709:m=bt709:p=bt709:r=tv," if p["hdr"] else ""
        o = WORK / f"part{i}.mp4"
        au = ["-i", f] if p["audio"] else ["-i", f, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono"]
        run("ffmpeg", "-v", "error", "-y", *au, "-map", "0:v:0", "-map", "0:a:0" if p["audio"] else "1:a:0", "-vf",
            f"{tm}fps=30,scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos,pad={w}:{h}:-1:-1,setsar=1,format=yuv420p",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", "-shortest", o)
        parts.append(o)
    if len(parts) == 1:
        parts[0].replace(SRC)
    else:
        (WORK / "parts.txt").write_text("".join(f"file '{p}'\n" for p in parts))
        run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", WORK / "parts.txt", "-c", "copy", SRC)
        for p in parts:
            p.unlink()
    return probe(SRC)


def duo(p: dict) -> str | None:
    """OBS kadri: yarmida yozuvchi, yarmida Preppy ekrani. Yozuvchi tomoni ("l"/"r") yoki None."""
    if p["w"] < 1.5 * p["h"]:
        return None
    from ugc.build import cutout
    c, n, W = cv2.VideoCapture(str(SRC)), 9, p["w"] // 2
    pr, me = {"l": 0, "r": 0}, {"l": 0, "r": 0}
    for i in range(n):
        c.set(cv2.CAP_PROP_POS_MSEC, (i + .5) * p["dur"] / n * 1000)
        ok, f = c.read()
        if not ok:
            continue
        for s, q in (("l", f[:, :W]), ("r", f[:, W:])):
            k = 368 / min(q.shape[:2])
            g = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[..., ::-1]
            d = vec.detect(g)
            if d and d[2] >= 60 and (r := vec.restore([g] * 3, [d] * 3)) is not None and vec.good(vec.health(r)):
                pr[s] += 1
            elif cutout(q) is not None:
                me[s] += 1
    for s, o in (("l", "r"), ("r", "l")):
        if pr[o] >= .4 * n and pr[s] <= 1 and me[s] >= .5 * n:
            return s
    return None


def split(p: dict, side: str) -> dict:
    """src.mp4 — yozuvchi (ovozi bilan), preppy.mp4 — Preppy ekrani. Chok atrofidagi 24 px tashlanadi."""
    W, tmp = p["w"] // 4 * 2, WORK / "duo.mp4"
    x = {"l": (0, W), "r": (W + 24, W)} if side == "r" else {"l": (0, W), "r": (W, W)}
    me, ai = (x[side][0], W - 24), x["r" if side == "l" else "l"]
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-g", "30"]
    run("ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex",
        f"[0:v]split[a][b];[a]crop={me[1]}:{p['h']}:{me[0]}:0[m];[b]crop={ai[1]}:{p['h']}:{ai[0]}:0[q]",
        "-map", "[m]", "-map", "0:a", *enc, "-c:a", "copy", tmp, "-map", "[q]", *enc, WORK / "preppy.mp4")
    tmp.replace(SRC)
    return dict(p, w=me[1], ai=[ai[1], p["h"]])


def audio16() -> np.ndarray:
    r = run("ffmpeg", "-v", "error", "-i", SRC, "-af", "highpass=f=80", "-ac", "1", "-ar", "16000", "-f", "f32le", "-")
    a = np.frombuffer(r.stdout, np.float32).copy()
    return a / max(.05, np.percentile(np.abs(a), 99.8)) * .8


def segments(a: np.ndarray) -> list[list[float]]:
    from faster_whisper.vad import VadOptions, get_speech_timestamps
    # 0.18: noutbuk karnayidan kelgan AI ovozi 0.5 da 62%, 0.18 da 97% topiladi (qo'lda belgilangan 240 so'zda o'lchangan)
    t = get_speech_timestamps(a, VadOptions(threshold=.18, min_silence_duration_ms=260, speech_pad_ms=90, max_speech_duration_s=11, min_speech_duration_ms=160))
    return [[round(x["start"] / 16000, 2), round(x["end"] / 16000, 2)] for x in t]


# ——— matnga o'girish
ASK = """Sen — audio yozuvni matnga o'giruvchisan. Ketma-ket kelgan qisqa audio bo'laklar bitta suhbatdan olingan: bir kishi (yozuvchi)
telefon yoki noutbukdagi sun'iy intellekt ustoz (ilova ovozi, masalan GoPrep'dagi Preppy) bilan gaplashadi, yoki shunchaki kameraga gapiradi.
Tillar aralash: o'zbek, ingliz, rus. Har bo'lak uchun AYNAN aytilganini yoz, hech narsa qo'shma va tuzatma. So'kinishni ham aynan yoz.
Eshitilmasa yoki gap bo'lmasa text ni bo'sh qoldir.
JSON massiv qaytar, har bo'lakka bitta obyekt:
{"id": bo'lak raqami, "who": "me" (yozuvchining o'z ovozi) | "ai" (ilova yoki sun'iy ovoz), "lang": "uz"|"en"|"ru",
 "text": aynan aytilgan matn (o'zbekcha bo'lsa lotin yozuvida), "say": o'sha matnning o'qilishi — faqat kichik lotin harflari, raqamlar aytilganidek so'z bilan,
 "uz": o'zbekcha ma'nosi (jonli, qisqa)}"""


def _mp3(a: np.ndarray) -> str:
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "16000", "-ac", "1", "-i", "-", "-b:a", "64k", "-f", "mp3", "-"],
                       input=a.tobytes(), capture_output=True, check=True)
    return base64.b64encode(r.stdout).decode()


def gemini(a: np.ndarray, S: list[list[float]]) -> list[dict]:
    from inbox.llm import GEMINI, _env, _gemini_models, extract_json
    key = _env("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY yo'q")
    out: dict[int, dict] = {}
    for b in range(0, len(S), 30):
        part = list(enumerate(S))[b:b + 30]
        parts: list[dict] = [{"text": ASK}]
        for i, (s, e) in part:
            parts += [{"text": f"Bo'lak {i}:"}, {"inlineData": {"mimeType": "audio/mp3", "data": _mp3(a[int(max(0, s - .05) * 16000):int((e + .05) * 16000)])}}]
        err = None
        for m in [m for m in _gemini_models() for _ in range(2)]:
            try:
                r = requests.post(f"{GEMINI}/models/{m}:generateContent", headers={"x-goog-api-key": key}, timeout=180,
                                  json={"contents": [{"role": "user", "parts": parts}],
                                        "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}})
                if r.status_code != 200:
                    raise RuntimeError(f"HTTP {r.status_code}")
                got = {int(x["id"]): x for x in extract_json("".join(p.get("text", "") for p in r.json()["candidates"][0]["content"]["parts"] if not p.get("thought")))}
                if len(set(got) & {i for i, _ in part}) < .9 * len(part):
                    raise RuntimeError("javob to'liq emas")
                out |= got
                err = None
                print(f"matn: {m}, {len(got)} bo'lak")
                break
            except Exception as e:  # noqa: BLE001
                err = f"{m}: {type(e).__name__} {str(e)[:80]}"
                print("matn:", err)
                time.sleep(6)
        if err:
            raise RuntimeError(err)
    return [dict(i=i, s=s, e=e, who=x.get("who") if x.get("who") in ("me", "ai") else "?", lang=str(x.get("lang", "?"))[:2], text=str(x.get("text") or "").strip(),
                 say=str(x.get("say") or x.get("text") or ""), uz=str(x.get("uz") or "").strip()) for i, (s, e) in enumerate(S) if (x := out.get(i))]


def whisper(a: np.ndarray, S: list[list[float]]) -> list[dict]:
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get("UGC_WHISPER", "large-v3-turbo"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    out = []
    for i, (s, e) in enumerate(S):
        x = a[int(s * 16000):int(e * 16000)]
        L = dict(m.detect_language(x)[2])
        lang = max(("uz", "en", "ru"), key=lambda k: L.get(k, 0) + (.15 if k == "uz" else 0) + (L.get("tr", 0) + L.get("az", 0) + L.get("kk", 0) if k == "uz" else 0))
        t = " ".join(z.text.strip() for z in m.transcribe(x, language=lang, beam_size=3, condition_on_previous_text=False)[0])
        out.append(dict(i=i, s=s, e=e, who="?", lang=lang, text=t, say=t, uz=""))
    print(f"matn: Whisper, {len(out)} bo'lak")
    return out


def latin(t: str) -> str:
    t = re.sub(r"[‘’ʻʼ`´]", "'", t.lower())
    return re.sub(r"[^a-z' ]+", " ", "".join(CYR.get(c, c) for c in t)).strip()


def align(a: np.ndarray, T: list[dict]) -> None:
    """Har so'zga [so'z, boshi, oxiri, ishonch] — MMS modeli matnni ovozga mahkamlaydi."""
    import torch
    import torchaudio
    B = torchaudio.pipelines.MMS_FA
    model, D = B.get_model(with_star=False), B.get_dict(star=None)
    for t in T:
        W = [w for w in latin(t["say"]).split() if any(c in D for c in w)]
        s0 = max(0, t["s"] - .1)
        x = torch.from_numpy(a[int(s0 * 16000):int((t["e"] + .1) * 16000)].copy())[None]
        t["words"] = []
        if not W:
            continue
        tok = [[D[c] for c in w if c in D] for w in W]
        try:
            with torch.inference_mode():
                em, _ = model(x)
            al, sc = torchaudio.functional.forced_align(em, torch.tensor([sum(tok, [])]), blank=0)
        except Exception:  # noqa: BLE001  — matn ovozdan uzun: vaqtlar teng bo'linadi
            d = (t["e"] - t["s"]) / len(W)
            t["words"] = [[w, round(t["s"] + i * d, 2), round(t["s"] + (i + 1) * d, 2), 0.0] for i, w in enumerate(W)]
            continue
        sp = torchaudio.functional.merge_tokens(al[0], sc[0].exp())
        r = x.shape[1] / em.shape[1] / 16000
        i = 0
        for w, k in zip(W, tok):
            q = sp[i:i + len(k)]
            i += len(k)
            t["words"].append([w, round(s0 + q[0].start * r, 2), round(s0 + q[-1].end * r, 2), round(float(np.mean([z.score for z in q])), 2)])


# ——— ko'rish
def sheet(dur: float) -> bool:
    """Kontakt varag'i (vaqt yozilgan) va maskot bor-yo'qligi."""
    n = int(min(32, max(8, dur / 4)))
    c = cv2.VideoCapture(str(SRC))
    im, hit = [], 0
    for i in range(n):
        t = (i + .5) * dur / n
        c.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, f = c.read()
        if not ok:
            continue
        k = 368 / min(f.shape[:2])
        g = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        d = vec.detect(g[..., ::-1])
        if d and d[2] >= 60 and (r := vec.restore([g[..., ::-1]] * 3, [d] * 3)) is not None and vec.good(vec.health(r)):
            hit += 1
        th = cv2.resize(f, (int(f.shape[1] * 300 / f.shape[0]), 300), interpolation=cv2.INTER_AREA)
        cv2.rectangle(th, (0, 0), (78, 24), (0, 0, 0), -1)
        cv2.putText(th, f"{t:.1f}s", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 255), 1, cv2.LINE_AA)
        im.append(th)
    cols = 8 if im[0].shape[1] < 260 else 4
    im += [np.zeros_like(im[0])] * (-len(im) % cols)
    cv2.imwrite(str(WORK / "sheet.jpg"), np.vstack([np.hstack(im[i:i + cols]) for i in range(0, len(im), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    return hit >= .3 * n


def write_md(J: dict) -> None:
    L = [f"Video: {J['dur']:.1f} s, {J['w']}×{J['h']}. Preppy (GoPrep maskoti) ko'rinadi: {'ha' if J['mascot'] else 'yo‘q'}.",
         *(["Kadr ikkiga bo'lingan (OBS): `me` klipda yozuvchining yuzi, `ai` klipda Preppy chiqadi; `ai` + `\"view\":\"cam\"` — Preppy gapirayotganda yozuvchining reaksiyasi."] if J.get("duo") else []),
         "Har gap: raqam | kim (me — yozuvchi, ai — ilova ovozi, ? — o'zing aniqla) | til | boshi–oxiri (s) | matn | o'zbekchasi", "So'zlar: so'z@boshi-oxiri (oxirida ? — vaqti noaniq)", ""]
    for t in J["segs"]:
        L.append(f"#{t['i']} | {t['who']} | {t['lang']} | {t['s']:.2f}–{t['e']:.2f} | {t['text']}" + (f" | {t['uz']}" if t["uz"] and t["uz"] != t["text"] else ""))
        L.append("   " + " ".join(f"{w}@{a:.2f}-{b:.2f}{'?' if c < .3 else ''}" for w, a, b, c in t["words"]))
    (WORK / "transcript.md").write_text("\n".join(L), encoding="utf-8")


def main(files: list[str], old: bool = False) -> dict:
    WORK.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    tick = lambda m: print(f"{m} ({time.time() - t0:.0f} s)", flush=True)   # noqa: E731
    p = normalise(files)
    tick(f"video: {p['w']}×{p['h']}, {p['dur']:.0f} s")
    if old:                                          # tuzatish: matn avvalgi ishdan (ugc.bot fetch yozgan)
        J = json.loads((WORK / "transcript.json").read_text(encoding="utf-8"))
        sheet(p["dur"])
        if J.get("duo"):
            split(p, J["duo"])
        write_md(J)
        return J
    side = duo(p)
    seen = sheet(p["dur"]) or bool(side)
    if side:
        p = split(p, side)
        tick("kadr ikkiga bo'lindi: yozuvchi va Preppy")
    a = audio16()
    S = segments(a)
    if not S:
        raise SystemExit("videoda gap topilmadi")
    tick(f"gaplar: {len(S)}")
    try:
        T = gemini(a, S)
    except Exception as e:  # noqa: BLE001
        print("Gemini ishlamadi, Whisper'ga o'tdim:", str(e)[:120])
        T = whisper(a, S)
    T = [t for t in T if t["text"]]
    tick("matn tayyor")
    align(a, T)
    tick("so'z vaqtlari tayyor")
    J = dict(w=p["w"], h=p["h"], dur=p["dur"], mascot=seen, segs=T)
    if side:
        J.update(duo=side, ai=p["ai"])
    (WORK / "transcript.json").write_text(json.dumps(J, ensure_ascii=False), encoding="utf-8")
    write_md(J)
    tick(f"tayyor; maskot: {J['mascot']}")
    return J


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if a != "--eski-matn"], "--eski-matn" in sys.argv)
