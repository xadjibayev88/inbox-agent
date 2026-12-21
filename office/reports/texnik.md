# Texnik hisobot — 2026-12-21

Quyidagi sabablar kod va workflow tahlilidan olingan taxminlar. Run loglari o'qilmadi (`gh run view` ruxsat so'radi).

## 1. status-agent / Status joylash — 9/9 yiqilgan, hech qachon muvaffaqiyatli bo'lmagan
- Yiqilgan joy: `joyla.yml` dagi "Agentni ishga tushirish" (`python agent.py --now`). Jadval va kodda xato topilmadi.
- Ehtimoliy sabab (secretlar):
  - `IG_ACCESS_TOKEN` yaroqsiz yoki muddati tugagan.
  - `VIDEO_REPO` + `VIDEO_REPO_TOKEN` (yoki `CLOUDINARY_URL`) yo'q — `agent.py:918` da RuntimeError.
- Yechim (egasi): status-agent Secrets'ida shu kalitlarni tekshirish, tokenni yangilash. Aniq sababni run logining oxirgi "RuntimeError" / "Instagram API xatosi" qatori ko'rsatadi.

## 2. Apex_Agent_Gemini / Signal va chorlov Reels — 13 dan 9 xato
- Qisman ishlayapti, ya'ni token butunlay yaroqsiz emas.
- Ehtimoliy sabablar:
  - `t.me/s/<kanal>` ochilmasa `signal_reels.py:281` `return 1` qiladi (vaqtinchalik tarmoq xatosi ham shunday).
  - Instagram API xatosi (limit yoki token) — `publish_reel` ichida.
- Yechim: logda "Kanal sahifasi ochilmadi" bo'lsa, `fetch_messages` ga 2–3 martalik qayta urinish qo'shish. "Instagram API xatosi" bo'lsa, tokenni yangilash. Logsiz o'zgartirish qilinmadi.

## 3. inbox-agent / Tuzatuvchi ❌
- Haqiqiy nosozlik emas: `repair.yml` faqat boshqa workflow yiqilganda ishlaydi, aks holda job "skipped" bo'ladi va health buni ❌ deb ko'rsatadi (xato 0).
- Tuzatuvchi faqat inbox-agent workflow'larini kuzatadi, shuning uchun 1 va 2-muammolarni o'zi tuzata olmaydi.

## Xulosa
Asosiy to'siq tashqi: status-agent Secrets (Instagram tokeni, video-repo kalitlari). Kod o'zgartirilmadi.
