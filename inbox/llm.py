"""LLM zanjiri: Gemini -> Groq -> Cerebras -> Mistral -> OpenRouter -> NVIDIA -> SambaNova -> Kimi (pullik zaxira).

shorts-agent/agent/story.py dagi zanjirdan olingan. Bittasi limitga yetsa yoki xato bersa,
keyingisi sinab ko'riladi. Kalitsiz provayderlar (pollinations, kilo, ovh) ataylab yo'q:
obunachilarning xabarlari kaliti bo'lmagan begona serverlarga yuborilmaydi.
"""
from __future__ import annotations

import json
import logging
import os
import re

import requests

log = logging.getLogger("inbox")

GEMINI = "https://generativelanguage.googleapis.com/v1beta"
GEMINI_FALLBACK = ["gemini-2.5-flash", "gemini-2.5-flash-lite"]

OPENAI_PROVIDERS = {
    "groq": ("GROQ_API_KEY", "https://api.groq.com/openai/v1",
             [r"gpt-oss-120b", r"qwen.*(235b|32b)", r"llama.*70b", r"llama"]),
    "cerebras": ("CEREBRAS_API_KEY", "https://api.cerebras.ai/v1",
                 [r"gpt-oss-120b", r"qwen.*235b", r"llama.*70b", r"llama"]),
    "mistral": ("MISTRAL_API_KEY", "https://api.mistral.ai/v1",
                [r"^mistral-medium-latest$", r"^mistral-large-latest$", r"^mistral-small-latest$"]),
    "openrouter": ("OPENROUTER_API_KEY", "https://openrouter.ai/api/v1",
                   [r"deepseek.*:free$", r"qwen.*:free$", r"llama.*70b.*:free$", r":free$"]),
    "nvidia": ("NVIDIA_API_KEY", "https://integrate.api.nvidia.com/v1",
               [r"deepseek-v\d", r"llama.*70b-instruct", r"qwen.*instruct"]),
    "sambanova": ("SAMBANOVA_API_KEY", "https://api.sambanova.ai/v1",
                  [r"deepseek-v\d", r"llama.*70b", r"qwen"]),
    # Kimi (Moonshot) pullik — oxirgi zaxira, faqat bepullarning hammasi ishlamasa ishlatiladi
    "kimi": ("KIMI_API_KEY", os.environ.get("KIMI_BASE_URL") or "https://api.moonshot.ai/v1",
             [r"kimi-k\d.*turbo", r"kimi-k[\d.]+$", r"kimi-latest", r"moonshot"]),
}
SKIP_MODELS = re.compile(r"guard|whisper|tts|embed|audio|image|vision|moderation|ocr|rerank|code|math|\bvl\b|-vl", re.I)
# 7B dan kichik modellar obunachilarga javob yozish uchun juda kuchsiz (masalan "lfm-3-1.7b")
SMALL_MODELS = re.compile(r"(?<![\d.])(0?\.\d+|[1-6](\.\d+)?)b\b", re.I)


def _env(name: str) -> str:
    return os.environ.get(name, "").strip()


def _gemini_models() -> list[str]:
    try:
        r = requests.get(f"{GEMINI}/models", headers={"x-goog-api-key": _env("GEMINI_API_KEY")},
                         params={"pageSize": 200}, timeout=20)
        r.raise_for_status()
        names = [m["name"].split("/")[-1] for m in r.json().get("models", [])
                 if "generateContent" in m.get("supportedGenerationMethods", [])]

        def ver(n: str) -> float:
            return float(re.search(r"\d+(?:\.\d+)?", n).group(0))

        flash = sorted((n for n in names if re.fullmatch(r"gemini-[\d.]+-flash", n)), key=ver, reverse=True)
        lite = sorted((n for n in names if re.fullmatch(r"gemini-[\d.]+-flash-lite", n)), key=ver, reverse=True)
        models = flash[:2] + lite[:1]
        if models:
            return models
    except Exception as e:  # noqa: BLE001
        log.warning("Gemini modellar ro'yxati olinmadi: %s", e)
    return GEMINI_FALLBACK


def _call_gemini(model: str, prompt: str) -> str:
    r = requests.post(
        f"{GEMINI}/models/{model}:generateContent",
        headers={"x-goog-api-key": _env("GEMINI_API_KEY"), "Content-Type": "application/json"},
        json={"contents": [{"role": "user", "parts": [{"text": prompt}]}],
              "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"}},
        timeout=120,
    )
    if r.status_code != 200:
        raise RuntimeError(f"Gemini {model} HTTP {r.status_code}: {r.text[:200]}")
    parts = r.json()["candidates"][0]["content"]["parts"]
    return "".join(p.get("text", "") for p in parts if not p.get("thought"))


def _pick_models(base: str, key: str, prefs: list[str], limit: int = 2) -> list[str]:
    r = requests.get(f"{base}/models", headers={"Authorization": f"Bearer {key}"}, timeout=20)
    r.raise_for_status()
    ids = [m["id"] for m in r.json().get("data", [])
           if not SKIP_MODELS.search(m["id"]) and not SMALL_MODELS.search(m["id"])]
    if "openrouter" in base:
        ids = [i for i in ids if i.endswith(":free")]  # pullik modellarga hech qachon tushmaslik
    chosen: list[str] = []
    for pat in prefs:
        chosen += [i for i in ids if i not in chosen and re.search(pat, i, re.I)]
    return (chosen or ids)[:limit]


def _call_openai(base: str, key: str, model: str, prompt: str) -> str:
    r = requests.post(
        f"{base}/chat/completions",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
        json={"model": model, "temperature": 0.4, "messages": [{"role": "user", "content": prompt}]},
        timeout=90,
    )
    if r.status_code != 200:
        raise RuntimeError(f"{model} HTTP {r.status_code}: {r.text[:200]}")
    msg = (r.json().get("choices") or [{}])[0].get("message") or {}
    text = msg.get("content") or ""
    if not text:
        raise RuntimeError("bo'sh javob")
    return text


_chain_cache: list | None = None


def chain() -> list:
    """[(nomi, funksiya(prompt) -> matn), ...] — faqat kaliti bor provayderlar."""
    global _chain_cache
    if _chain_cache is not None:
        return _chain_cache
    out = []
    if _env("GEMINI_API_KEY"):
        for m in _gemini_models():
            out.append((f"gemini/{m}", lambda p, m=m: _call_gemini(m, p)))
    for name, (var, base, prefs) in OPENAI_PROVIDERS.items():
        key = _env(var)
        if not key:
            continue
        try:
            for m in _pick_models(base, key, prefs):
                out.append((f"{name}/{m}", lambda p, b=base, k=key, m=m: _call_openai(b, k, m, p)))
        except Exception as e:  # noqa: BLE001
            log.warning("%s modellari olinmadi: %s", name, e)
    log.info("Model zanjiri: %s", ", ".join(n for n, _ in out) or "(bo'sh)")
    _chain_cache = out
    return out


def extract_json(text: str):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    m = re.search(r"[\[{].*[\]}]", text, re.S)
    if not m:
        raise ValueError("JSON topilmadi")
    raw = re.sub(r",\s*([\]}])", r"\1", m.group(0))
    return json.loads(raw)


CHAIN_DEADLINE = 240  # soniya: bepul modellar zanjiri bitta to'plamda 20 daqiqa osilib qolgan (2026-12-17)


def ask_json(prompt: str, validate=None):
    """Zanjir bo'yicha birinchi to'g'ri JSON javobni qaytaradi."""
    import time
    last, end = None, time.time() + CHAIN_DEADLINE
    for name, call in chain():
        if time.time() > end:
            last = f"{CHAIN_DEADLINE}s muddat tugadi"
            break
        try:
            data = extract_json(call(prompt))
            if validate:
                validate(data)
            log.info("Javob: %s", name)
            return data
        except Exception as e:  # noqa: BLE001
            last = e
            log.warning("%s ishlamadi: %s", name, e)
    raise RuntimeError(f"Hech bir model javob bermadi: {last}")
