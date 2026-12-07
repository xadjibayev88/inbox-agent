# Texnik hisobot (2026-12-07)

Kod o'zgartirilmadi. Ikkala muammo ham kod xatosi emas, kalit (token) muammosi. Kalitni egasi yangilashi kerak.

## Muammolar
1. **status-agent / Status joylash** (24 soatda 9/9 yiqilgan, 35 soat muvaffaqiyatsiz): Instagram API 401 qaytardi, `OAuthException code 190` ("session has been invalidated"). Instagram access token bekor bo'lgan. Video yaratish va artifact yuklash o'tadi, faqat joylash yiqiladi.
   - Yechim: @h6yotiy uchun Meta'da yangi long-lived token oling va status-agent repo secret'ida yangilang. Tokenni hech qaysi faylga yozmang.
2. **inbox-agent / Kunlik xulosa** (hech qachon muvaffaqiyatli ishlamagan): `inbox/digest.py` Telegram `sendMessage` da `Unauthorized` oladi. `INBOX_BOT_TOKEN` secret'i yaroqsiz yoki noto'g'ri. Workflow (`digest.yml`) to'g'ri.
   - Yechim: @BotFather'dan joriy tokenni oling (kerak bo'lsa `/revoke`), inbox-agent repo secret'i `INBOX_BOT_TOKEN` ni yangilang, `TELEGRAM_OWNER_ID` ni tekshiring.

## Tekshirilmadi
"Inbox" va "Ofis" workflow'laridagi bittadan xato. "Inbox" xatosi shu bot tokeni bilan bog'liq bo'lishi mumkin.

## Xulosa
Ikki token yangilansa (Instagram va `INBOX_BOT_TOKEN`), avtomatlar tiklanadi.
