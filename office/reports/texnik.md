# Texnik hisobot (2026-12-25)

Run loglari o'qilmadi (`gh run view` ruxsati yo'q). Sabablar kodni o'qishdan chiqarilgan **taxminlar**. Hech narsa o'zgartirilmadi.

## Muammolar
1. **status-agent / Status joylash** (9/9 yiqilgan, hech qachon ishlamagan). Ehtimol Secrets yetishmayapti yoki eskirgan: `IG_ACCESS_TOKEN`, `VIDEO_REPO`, `VIDEO_REPO_TOKEN` (yoki `CLOUDINARY_URL`). Kod va cron to'g'ri ko'rinadi. Kerak: Secrets'ni tekshirish, so'ng workflow'ni qo'lda ishga tushirish. Log: https://github.com/xadjibayev88/status-agent/actions/runs/51675372080
2. **Apex_Agent_Gemini / Signal va chorlov Reels** (12/13 yiqilgan). Ehtimol `IG_ACCESS_TOKEN` eskirgan, Instagram kunlik limiti yoki `GEMINI_API_KEY` kvotasi tugagan. 13 ta cron ortiqcha urinish yaratadi. Kerak: logdagi aniq xatoni ko'rish: https://github.com/xadjibayev88/Apex_Agent_Gemini/actions/runs/51669803220
3. **Apex_Agent_Gemini / Forex maktabi** (41 soatdan beri ishlamagan). Dars matnlari normal, kontent xatosi yo'q. Ehtimol `TELEGRAM_BOT_TOKEN` yoki `TELEGRAM_CHANNEL` yo'q yoki noto'g'ri, yoki bot kanalda admin emas. Kerak: `school.yml` ni qo'lda ishga tushirib logni ko'rish. `school_state.json` ni qo'lda tahrirlama.
4. **inbox-agent / Tuzatuvchi** (❌, lekin 0 xato, 42 ta run). Ehtimol soxta signal. Hech narsa kerak emas.

## Xulosa
Muammolar kod xatosi emas, tashqi sabab (kalit, token, kvota) ko'rinadi. Aniq tasdiqlash uchun run loglarini o'qish kerak.
