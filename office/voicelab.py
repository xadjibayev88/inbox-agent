"""VoiceLab (voicelab.uz) — o'zbekcha diktor ovozi. Egasi 2026-12-25: «Ovozni voicelab da qil».
Hujjat: https://docs.voicelab.uz/api/tts. Kalit: VOICELAB_API_KEY (ruxsatlari: tts:write, tts:read, voices:read).

VoiceLab so'z vaqtlarini bermaydi. Shuning uchun har gap alohida ovozlanadi: gap chegarasi aniq bo'ladi,
gap ichida vaqt so'zlarning uzunligiga qarab bo'linadi."""
from __future__ import annotations

import array
import hashlib
import io
import os
import re
import time
import wave

import requests

API = "https://api.voicelab.uz"
LANG = "uz"
RATE = 24000
MAX_CHARS = 1500        # bitta video uchun; tasodifiy uzun matn bepul limitni yeb qo'ymasin
PAUSE = 0.18            # gaplar orasidagi sukut, soniya
SILENCE = 330           # shundan past amplituda — sukut
SKIP_VOICES = ("sardor",)   # egasi 2026-12-18: «faqat Sardor ovozi bo'lmasin»
DELIVERY = {"neutral", "happy", "sad", "excited", "angry", "calm", "whispering", "sarcastic"}
EVENTS = {"laugh", "sigh", "gasp", "cry", "breath", "cough", "short pause", "long pause"}
SAME_AS = {"warmly": "calm", "curious": "neutral", "whispers": "whispering", "laughs": "laugh", "sighs": "sigh"}


class VoiceLabError(RuntimeError):
    pass


def sentences(text: str) -> list[str]:
    """Matnni gaplarga bo'ladi; juda qisqa gap («Voy!») keyingisiga qo'shiladi, ohang uzilmasin."""
    parts = [p.strip() for p in re.split(r"(?<=[.!?…])\s+|\n+", text) if p.strip()]
    out: list[str] = []
    for p in parts:
        if out and len(plain(out[-1])) < 14:
            out[-1] = f"{out[-1]} {p}"
        else:
            out.append(p)
    return [p for p in out if plain(p)]


def plain(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", text)).strip()


def adapt_tags(parts: list[str], model: str) -> list[str]:
    """ElevenLabs uslubidagi [teg]larni VoiceLab tegiga o'giradi. Ohang keyingi gapga ham o'tadi (gaplar alohida ketadi)."""
    if model != "lison-v2":
        return [plain(p) for p in parts]
    mood, out = "", []
    for p in parts:
        first = mood

        def swap(m: re.Match) -> str:
            nonlocal mood
            tag = m.group(1).strip().lower()
            tag = SAME_AS.get(tag, tag)
            if tag in DELIVERY:
                mood = tag
            return f"[{tag}]" if tag in DELIVERY | EVENTS else " "

        body = re.sub(r"\s+", " ", re.sub(r"\[([^\]]*)\]", swap, p)).strip()
        out.append(f"[{first}] {body}" if first and not re.match(r"\[(%s)\]" % "|".join(DELIVERY), body) else body)
    return out


def pick_model(catalog: dict) -> str:
    want = os.environ.get("VOICELAB_MODEL", "").strip()
    if want:
        return want
    able = [m["id"] for m in catalog.get("models", []) if LANG in m.get("languages", [])]
    if not able:
        raise VoiceLabError("hisobda o'zbekcha model yo'q")
    return "lison-v2" if "lison-v2" in able else able[0]


def pick_voice(voices: list[dict]) -> dict:
    """Har safar bitta ovoz: brend ovozi o'zgarib turmasin. Faqat o'zbek ovozi (xizmat boshqa tillarnikini ham qaytaradi),
    Sardor emas; hikoya o'qishga mo'ljallangan sun'iy ovoz birinchi — real odam ovozidan ko'ra xavfsiz."""
    ok = [v for v in voices if v.get("language") == LANG and not any(s in v.get("name", "").lower() for s in SKIP_VOICES)]
    if not ok:
        raise VoiceLabError("mos o'zbekcha ovoz topilmadi")

    def rank(v: dict) -> tuple:
        about = f"{v.get('description') or ''} {v.get('short_description') or ''}".lower()
        return ("synthetic" not in about and "sintetik" not in about, "narration" not in (v.get("category") or "").lower(),
                v.get("gender") != "male", v.get("featured_rank") or 999, v.get("name", ""), v["id"])
    return min(ok, key=rank)


def trim(pcm: array.array, keep: float = 0.04) -> array.array:
    """Bosh va oxiridagi sukutni oladi, ozgina havo qoldiradi."""
    a, b = 0, len(pcm)
    while a < b and abs(pcm[a]) < SILENCE:
        a += 1
    while b > a and abs(pcm[b - 1]) < SILENCE:
        b -= 1
    if a >= b:
        return pcm
    air = int(keep * RATE)
    return pcm[max(0, a - air):min(len(pcm), b + air)]


def word_times(sentence: str, start: float, length: float) -> list[dict]:
    """Gap ichidagi so'z vaqtlari: so'z uzunligi va tinish belgisidagi pauza bo'yicha."""
    toks = plain(sentence).split()
    if not toks:
        return []
    w = [len(t) + 1 + (1.5 if t[-1] in ",;:—" else 0) for t in toks]
    span, total, at, out = max(length - 0.06, 0.1), sum(w), start + 0.03, []
    for t, k in zip(toks, w):
        d = span * k / total
        out.append({"w": t, "a": round(at, 3), "b": round(at + d * 0.92, 3)})
        at += d
    return out


def read_wav(blob: bytes) -> array.array:
    with wave.open(io.BytesIO(blob)) as f:
        if (f.getframerate(), f.getnchannels(), f.getsampwidth()) != (RATE, 1, 2):
            raise VoiceLabError(f"kutilmagan ovoz formati: {f.getparams()}")
        return array.array("h", f.readframes(f.getnframes()))


class Client:
    def __init__(self, key: str, http=requests, sleep=time.sleep):
        self.h, self.http, self.sleep = {"Authorization": f"Bearer {key}"}, http, sleep

    def _get(self, path: str, **params) -> dict:
        r = self.http.get(f"{API}{path}", headers=self.h, params=params, timeout=30)
        self._check(r)
        return r.json()

    @staticmethod
    def _check(r) -> None:
        if r.status_code < 400:
            return
        try:
            code = r.json()["error"]["code"]
        except Exception:  # noqa: BLE001 — xato matni JSON bo'lmasligi mumkin
            code = r.text[:120]
        hint = {401: "kalit noto'g'ri yoki o'chirilgan", 402: "bepul limit yoki kredit tugagan",
                403: "kalitga tts:write, tts:read, voices:read ruxsatlari kerak"}.get(r.status_code, "")
        raise VoiceLabError(f"{r.status_code} {code}{' — ' + hint if hint else ''}")

    def choose(self) -> tuple[str, dict]:
        model = pick_model(self._get("/v1/tts/languages"))
        fixed = os.environ.get("VOICELAB_VOICE_ID", "").strip()
        if fixed:
            return model, {"id": fixed, "name": fixed}
        return model, pick_voice(self._voices(model))

    def _voices(self, model: str) -> list[dict]:
        out: list[dict] = []
        for page in range(1, 11):
            d = self._get("/v1/voices", language=LANG, model_id=model, page_size=100, page=page)
            out += d.get("data", [])
            if not (d.get("pagination") or {}).get("has_next"):
                break
        return out

    def say(self, text: str, model: str, voice: str) -> bytes:
        body = {"text": text, "language": LANG, "voice_id": voice, "model_id": model, "use_cache": True}
        # Bir xil matn — bir xil kalit: qayta urinish ikki marta kredit yechmaydi.
        idem = hashlib.sha256(f"{model}|{voice}|{text}".encode()).hexdigest()[:40]
        for i in range(3):
            r = self.http.post(f"{API}/v1/tts", headers={**self.h, "Idempotency-Key": idem}, json=body, timeout=(10, 215))
            if r.status_code not in (429, 500, 502, 503) or i == 2:
                break
            self.sleep(float(r.headers.get("Retry-After") or 3 * (i + 1)))
        self._check(r)
        return r.content if r.status_code == 200 else self._wait(r.json()["status_url"])

    def _wait(self, path: str) -> bytes:
        for _ in range(90):
            self.sleep(2)
            job = self._get(path if path.startswith("/") else path.replace(API, "", 1))
            if job["status"] == "completed":
                r = self.http.get(job["audio_url"], timeout=60)   # imzolangan havola, kalit yuborilmaydi
                self._check(r)
                return r.content
            if job["status"] == "failed":
                raise VoiceLabError(f"ovoz yasalmadi: {(job.get('error') or {}).get('code')}")
        raise VoiceLabError("ovoz 3 daqiqada tayyor bo'lmadi")


def narrate(text: str, key: str, client: Client | None = None) -> tuple[bytes, list[dict], str]:
    """(WAV, so'z vaqtlari, ovoz nomi)."""
    if len(text) > MAX_CHARS:
        raise VoiceLabError(f"matn {len(text)} belgi, chegara {MAX_CHARS}: qisqartiring")
    c = client or Client(key)
    model, voice = c.choose()
    parts = sentences(text)
    pcm, words = array.array("h"), []
    gap = array.array("h", bytes(2 * int(PAUSE * RATE)))
    for shown, spoken in zip(parts, adapt_tags(parts, model)):
        piece = trim(read_wav(c.say(spoken, model, voice["id"])))
        if pcm:
            pcm.extend(gap)
        words += word_times(shown, len(pcm) / RATE, len(piece) / RATE)
        pcm.extend(piece)
    out = io.BytesIO()
    with wave.open(out, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(pcm.tobytes())
    return out.getvalue(), words, f"{voice['name']} ({model})"
