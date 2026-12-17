# Texnik hisobot — 2026-12-17

Muammolar bor. Sabablar kod va workflow tahlilidan olingan taxminlar: run loglarini o'qiy olmadik, `gh` ruxsat so'radi.

## 1. status-agent / Status joylash ❌
- 24 soatda 13/13 yiqilgan, 270 soatdan beri muvaffaqiyatli ishlamagan.
- Yiqilgan joy: `joyla.yml` dagi "Agentni ishga tushirish" qadami (`python agent.py --now`). Kod va jadvalda xato topilmadi.
- Ehtimoliy sabab: Instagram `IG_ACCESS_TOKEN` muddati tugagan (uzoq token 60 kun). Boshqa ehtimol: `VIDEO_REPO_TOKEN` yoki `CLOUDINARY_URL`.
- Tuzatish: Meta'dan yangi uzoq muddatli token olib, `status-agent` repo secretini yangilash. Kod o'zgartirilmadi.

## 2. Apex_Agent_Gemini / Signal va chorlov Reels (13/18 xato)
- Ehtimoliy sabab: `signal_reels.py` Instagramga joylashda yiqiladi, token xuddi shu. Forex maktabi ishlayapti, demak Telegram va Gemini kalitlari yaxshi.
- Tuzatish: shu repodagi `IG_ACCESS_TOKEN` ni ham yangilash. Tuzalmasa, run logidan "Instagram API xatosi" qatorini ko'rish.

## 3. inbox-agent / Tuzatuvchi ❌
- Haqiqiy nosozlik emas: 45 ishga tushishda 0 xato. Yiqilish bo'lmaganda job "skipped" bo'ladi, health buni ❌ deb ko'rsatadi.
- Tuzatuvchi faqat inbox-agent workflowlarini kuzatadi, status-agent va Apex ni kuzatmaydi.

## Xulosa
Asosiy muammo bitta: Instagram tokeni (ehtimol). U status-agent va Apex Reels'ni to'xtatgan. Tuzatish egasining Meta tokenini yangilashini talab qiladi.
