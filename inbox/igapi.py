"""Instagram API manzili: token turiga qarab.

- Instagram Login tokeni (IGAA...) → graph.instagram.com, «me» — akkauntning o'zi.
- Facebook / Business tizim foydalanuvchisi tokeni (EAA...) → graph.facebook.com, «me» o'rniga
  Instagram akkaunt ID'si qo'yiladi (Unified login, egasi buyrug'i 2026-12-03).
"""
from __future__ import annotations

import os

IG_BASE = "https://graph.instagram.com/v23.0"
FB_BASE = "https://graph.facebook.com/v23.0"
# Instagram professional akkaunt ID'lari (ochiq ma'lumot, kalit emas). Env IG_USER_ID_<NOM> ustun turadi.
KNOWN_IDS = {
    "IG_TOKEN_GOTOPIC": "17841419006585049",
    "IG_TOKEN_VOILA": "17841460235704486",
    "IG_TOKEN_APEXWEALTHS": "17841432851262699",
    "IG_TOKEN_H6YOTIY": "17841476061797883",
    "IG_TOKEN_APEXTRADER": "17841417027056692",
    "IG_TOKEN_SAFAR": "17841441737487352",
}


def is_fb(token: str) -> bool:
    return token.startswith("EAA")


def ig_user_id(token_env: str) -> str:
    return os.environ.get(token_env.replace("IG_TOKEN_", "IG_USER_ID_"), "").strip() or KNOWN_IDS.get(token_env, "")


def url(token: str, token_env: str, path: str) -> str:
    """API manzili: Facebook tokenida «me» va «me/...» Instagram akkaunt ID'siga almashtiriladi."""
    if not is_fb(token):
        return f"{IG_BASE}/{path}"
    if path == "me" or path.startswith("me/"):
        uid = ig_user_id(token_env)
        if not uid:
            raise RuntimeError(f"{token_env}: Facebook tokeni uchun Instagram akkaunt ID'si kerak (IG_USER_ID_...)")
        path = uid + path[2:]
    return f"{FB_BASE}/{path}"


def fields(token: str, path: str, params: dict | None) -> dict | None:
    """graph.facebook.com'da «user_id» maydoni yo'q — «id» ishlatiladi."""
    if params and is_fb(token) and path == "me" and "fields" in params:
        params = {**params, "fields": params["fields"].replace("user_id", "id")}
    return params
