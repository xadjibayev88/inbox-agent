"""ElevenLabs ovozi: <JOB>/voice.txt → <JOB>/voice.mp3 + <JOB>/voice.words.json (har so'z boshlanish vaqti).
Egasining qarori (2026-12-02): barcha videolar doim «Qo'qonlik smmchi Yusufxon» ovozida (voice_id xrpEtydi1ZmspNmYkdHD), eleven_v4.
python3 office/voice.py <JOB_papka>        (ELEVENLABS_API_KEY kerak; bo'lmasa ovozsiz davom etiladi)"""
import base64
import json
import os
import sys
from pathlib import Path

import requests

VOICE_ID = "xrpEtydi1ZmspNmYkdHD"   # Qo'qonlik smmchi Yusufxon — o'zgartirilmaydi (egasi buyrug'i)
MODEL_ID = "eleven_v4"


def words_from_alignment(al: dict) -> list[dict]:
    """Harf vaqtlaridan so'z vaqtlari: [{w, a, b}]; [teg]lar tashlab yuboriladi."""
    chars, starts, ends = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    out, cur, a, depth = [], "", None, 0
    for ch, s, e in zip(chars, starts, ends):
        if ch == "[":
            depth += 1
        if depth:
            if ch == "]":
                depth -= 1
            continue
        if ch.isspace():
            if cur:
                out.append({"w": cur, "a": round(a, 3), "b": round(b, 3)})
            cur, a = "", None
            continue
        if a is None:
            a = s
        cur += ch
        b = e
    if cur:
        out.append({"w": cur, "a": round(a, 3), "b": round(b, 3)})
    return out


def main() -> int:
    job = Path(sys.argv[1])
    text = (job / "voice.txt").read_text(encoding="utf-8").strip() if (job / "voice.txt").exists() else ""
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not text:
        print("voice.txt yo'q — ovozsiz")
        return 0
    if not key:
        print("ELEVENLABS_API_KEY yo'q — ovozsiz (egasi inbox-agent Secrets'ga qo'shishi kerak)")
        return 0
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps",
                      headers={"xi-api-key": key, "content-type": "application/json"},
                      json={"text": text, "model_id": MODEL_ID}, timeout=180)
    if r.status_code != 200:
        print(f"ElevenLabs xatosi {r.status_code}: {r.text[:200]}")
        return 1
    d = r.json()
    (job / "voice.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    al = d.get("normalized_alignment") or d.get("alignment") or {}
    words = words_from_alignment(al) if al else []
    (job / "voice.words.json").write_text(json.dumps(words, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Ovoz tayyor: {len(words)} so'z, oxiri {words[-1]['b'] if words else 0} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
