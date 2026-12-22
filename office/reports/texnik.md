# Texnik hisobot (2026-12-22)

Ikki avtomat yiqilyapti. Sababi aniq emas: `gh run view --log-failed` ga ruxsat yo'q, shuning uchun loglar o'qilmadi. Kodga o'zgartirish kiritilmadi.

## 1. status-agent / Status joylash (9/9 yiqilgan, hech qachon o'tmagan)
- Ehtimol, Secrets yetishmayapti: `IG_ACCESS_TOKEN`, `VIDEO_REPO`, `VIDEO_REPO_TOKEN` (yoki `CLOUDINARY_URL`).
- Tuzatish: Settings → Secrets'ni tekshirish, so'ng ishni `faqat_test=false` bilan qo'lda ishga tushirish. Log aniq xatoni ko'rsatadi.

## 2. Apex_Agent_Gemini / Signal va chorlov Reels (13/13 yiqilgan)
- Ehtimol, `IG_ACCESS_TOKEN` muddati tugagan, `publish_to_repo` tokenida huquq yo'q yoki pytest qadami yiqilyapti.
- Shu repodagi "Forex maktabi" ishlayapti, demak muammo Reels yoki Instagram tokenida.
- Tuzatish: oxirgi yiqilgan run'da qaysi qadam qizil ekanini ko'rish. Token bo'lsa, uni yangilash kerak.

## Muammo emas
- Tuzatuvchi ❌: 45 ta ishga tushish, 0 xato. Shartga mos kelmagan job o'tkazib yuborilgan, shuning uchun ❌ ko'rinyapti.
- Xm-Forex: 24 tadan 1 xato. Keyingi ishga tushishlar o'tgan, vaqtinchalik xato.

Eslatma: sabablar taxmin, loglar o'qilmagan. `gh run view` ga ruxsat berilsa, aniqlanadi.
