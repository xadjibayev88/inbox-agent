# Texnik hisobot — 2026-11-29

## 1. Mirai sinovi — 2/3 xato
- Holat: hal. Xato run 46194164389 `push` hodisasidan ishga tushgan ("Unsupported event type: push"). Hozirgi `mirai-test.yml` faqat `workflow_dispatch`, qo'lda ishga tushirilgan run muvaffaqiyatli.
- Qilindi: hech narsa (kod xatosi yo'q). Xatolar health oynasidan chiqib ketgach yo'qoladi.

## 2. Ofis (4 xato) va Tuzatuvchi (2 xato)
- Sabab: `plan` bosqichida Claude `--max-turns` (18/30) limitiga yetgan ("error_max_turns"); biri `channels` da is_error. Tuzatuvchi ham shu runlarni ta'mirlashda yiqilgan.
- Holat: workflow'da limitlar allaqachon 25/50 ga ko'tarilgan; hozirgi run 46216973754 da `plan` muvaffaqiyatli (2m39s), make/channels davom etmoqda.
- Qoldi: shu run tugagach natijani tekshirish. Yana error_max_turns chiqsa, limitni oshirish.

## 3. Xm-Forex Kunlik Reels va Telegram kunlik post
- Sabab: 2026-11-10 dan 401 (bot tokeni eskirgan); `telegram-post.yml` jadvali ataylab o'chirilgan, kunlik darslar Apex_Agent_Gemini "Forex maktabi" dan chiqadi. Daily Reels ham o'sha kundan xato bergan.
- Egasi: bu ikki avtomat kerak bo'lmasa, health.py ro'yxatidan chiqarish; kerak bo'lsa Xm-Forex da TELEGRAM_BOT_TOKEN yangilash.
