"""Diktor ovozi: <JOB>/voice.txt → <JOB>/voice.mp3 + <JOB>/voice.words.json (har so'z boshlanish vaqti).
Egasining qarori (2026-12-25): ovoz VoiceLab'da (voicelab.uz) — office/voicelab.py, kalit VOICELAB_API_KEY.
Zaxira: ElevenLabs («Qo'qonlik smmchi Yusufxon»), faqat ELEVENLABS_API_KEY bo'lsa. Hech qaysi kalit bo'lmasa — ovozsiz.
python3 office/voice.py <JOB_papka>"""
import base64
import json
import os
import subprocess
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voicelab  # noqa: E402

VOICE_ID = "xrpEtydi1ZmspNmYkdHD"   # ElevenLabs zaxirasi: Qo'qonlik smmchi Yusufxon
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


def save(job: Path, words: list[dict], who: str) -> int:
    (job / "voice.words.json").write_text(json.dumps(words, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Ovoz tayyor ({who}): {len(words)} so'z, oxiri {words[-1]['b'] if words else 0} s")
    return 0


def by_voicelab(job: Path, text: str, key: str) -> int:
    wav, words, who = voicelab.narrate(text, key)
    # Balandlik har videoda bir xil: -16 LUFS, cho'qqi -1.5 dB.
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", "44100",
                    "-b:a", "160k", str(job / "voice.mp3")], input=wav, check=True)
    return save(job, words, f"VoiceLab, {who}")


def by_elevenlabs(job: Path, text: str, key: str) -> int:
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps",
                      headers={"xi-api-key": key, "content-type": "application/json"},
                      json={"text": text, "model_id": MODEL_ID}, timeout=180)
    if r.status_code != 200:
        print(f"ElevenLabs xatosi {r.status_code}: {r.text[:200]}")
        return 1
    d = r.json()
    (job / "voice.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    al = d.get("normalized_alignment") or d.get("alignment") or {}
    return save(job, words_from_alignment(al) if al else [], "ElevenLabs")


def main() -> int:
    job = Path(sys.argv[1])
    text = (job / "voice.txt").read_text(encoding="utf-8").strip() if (job / "voice.txt").exists() else ""
    lab, eleven = (os.environ.get(k, "").strip() for k in ("VOICELAB_API_KEY", "ELEVENLABS_API_KEY"))
    if not text:
        print("voice.txt yo'q — ovozsiz")
        return 0
    if not lab and not eleven:
        print("VOICELAB_API_KEY yo'q — ovozsiz (egasi inbox-agent Secrets'ga qo'shishi kerak)")
        return 0
    if lab:
        try:
            return by_voicelab(job, text, lab)
        except (voicelab.VoiceLabError, requests.RequestException, subprocess.CalledProcessError) as e:
            print(f"VoiceLab xatosi: {e}")
            if not eleven:
                return 1
    return by_elevenlabs(job, text, eleven)


if __name__ == "__main__":
    sys.exit(main())
