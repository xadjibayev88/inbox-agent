# Texnik hisobot (2026-12-23)

Ikki avtomat yiqilyapti. Sababi aniq emas: `gh run view --log-failed` ga ruxsat yo'q, loglar o'qilmadi. Kodga o'zgartirish kiritilmadi.

## 1. status-agent / Status joylash (9/9 yiqilgan, hech qachon o'tmagan)
- Ehtimol, Secrets yetishmayapti yoki yaroqsiz: `IG_ACCESS_TOKEN`, `VIDEO_REPO` + `VIDEO_REPO_TOKEN` (yoki `CLOUDINARY_URL`). `agent.py --now` shu kalitlar bo'lmasa to'xtaydi.
- Tuzatish: repo Settings → Secrets'ni tekshirish, so'ng ishni `faqat_test=false` bilan qo'lda ishga tushirish.

## 2. Apex_Agent_Gemini / Signal va chorlov Reels (12/13 yiqilgan)
- Ehtimol, `IG_ACCESS_TOKEN` muddati tugagan yoki `publish_to_repo` tokenida huquq yo'q. `t.me/s/...` sahifasi ochilmasa ham `main()` 1 qaytaradi.
- Shu repodagi "Forex maktabi" ishlayapti, demak Telegram va Gemini kalitlari yaroqli.
- Tuzatish: yiqilgan run'da qaysi qadam qizil ekanini ko'rish. Token xatosi bo'lsa, yangilash.

## Muammo emas
- Tuzatuvchi ❌: 45 ta ishga tushish, 0 xato. Shart bajarilmagan job o'tkazib yuboriladi (skipped), panel buni ❌ deb ko'rsatadi.
- Ixtiyoriy: health skriptida `skipped` ni xato deb sanamaslik.

Eslatma: sabablar taxmin, loglar o'qilmagan. `gh run view` ga ruxsat berilsa yoki yiqilgan qadam nomi ma'lum bo'lsa, aniqlanadi.
