# Texnik hisobot (2026-12-25)

Muammolar bor, lekin sabablari aniqlanmadi: `gh run view/list` buyruqlari ruxsat so'ramoqda (ham ishchi, ham men uchun bloklangan). Hech narsa o'zgartirilmadi.

1. **status-agent / Status joylash** — 9/9 yiqilgan, hech qachon ishlamagan.
   Sabab: noma'lum (log o'qilmadi). Hech qachon ishlamagani odatda sozlash xatosini bildiradi (kalit/secret yo'q yoki workflow xatosi).
   Log: https://github.com/xadjibayev88/status-agent/actions/runs/51675372080
2. **Apex_Agent_Gemini / Signal va chorlov Reels** — 12/13 yiqilgan.
   Sabab: noma'lum. Bitta ish o'tgani uchun kod to'liq buzuq emas. Tashqi sabab bo'lishi mumkin (API limiti, token muddati).
   Log: https://github.com/xadjibayev88/Apex_Agent_Gemini/actions/runs/51669803220
3. **Apex_Agent_Gemini / Forex maktabi** — 43 soat ishlamagan. Oxirgi ish 12-24 12:28 UTC da yiqilgan, keyin yangi ish chiqmagan.
   Sabab: noma'lum. Jadval to'xtagan bo'lishi mumkin.

**Keyingi qadam:** `gh run view <id> -R <repo> --log-failed` va `gh run list` buyruqlariga ruxsat berilsa, sabab topiladi va xavfsiz tuzatish qilinadi.

Eslatma: inbox-agent ichidagi "Tuzatuvchi" (❌, 0 xato) va "Ofis" (1 xato) holatlari ham tekshirilmadi.
