# Texnik hisobot (2026-12-15)

Uchala muammo ham kodda emas, kalit/token yaroqsizligida. Kodga o'zgartirish kiritilmadi.

1. **status-agent / Status joylash** (8/8 yiqildi, 237 soat ishlamagan)
   - Sabab: Instagram API 401 `OAuthException 190`. Parol o'zgargani uchun sessiya bekor bo'lgan, `IG_ACCESS_TOKEN` yaroqsiz.
   - Yechim: yangi uzoq muddatli token olib, status-agent secret `IG_ACCESS_TOKEN` ni yangilash.

2. **Apex_Agent_Gemini / Signal va chorlov Reels** (7/13 yiqildi)
   - Sabab: xuddi shu `OAuthException 190` (`ig_user_id()` so'rovida). Secret nomi tekshirilmadi.
   - Yechim: shu repodagi Instagram token secretini yangilash. Ehtimol 1-band bilan bir xil token ikkalasini tuzatadi.

3. **inbox-agent / Kunlik xulosa** (hech qachon muvaffaqiyatli ishlamagan)
   - Sabab: `telegram.notify_owner` da `Telegram sendMessage: Unauthorized`. `INBOX_BOT_TOKEN` yaroqsiz bo'lishi taxmin qilinadi (tekshirilmadi, chunki Inbox runlari xatosiz o'tmoqda).
   - Yechim: BotFather'da tokenni tekshirish yoki yangilash, `INBOX_BOT_TOKEN` secretini almashtirish, `TELEGRAM_OWNER_ID` va botga `/start` borligini tekshirish.

**Xulosa:** 1 va 2 — bitta sabab (Instagram parol o'zgargani); kalitlarni yangilash kerak, kod to'g'ri.
