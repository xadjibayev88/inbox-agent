# Texnik hisobot (2026-12-24)

Run loglari o'qilmadi (`gh run view` ruxsat etilmadi). Quyidagi sabablar kod tahlilidan olingan, tasdiqlanmagan.

## 1. status-agent / Status joylash — ❌ (9/9 xato, hech qachon o'tmagan)
- Workflow (`joyla.yml`) va `agent.py --now` kodi to'g'ri.
- Ehtimoliy sabab: Secrets yo'q yoki yaroqsiz. Kerak: `IG_ACCESS_TOKEN`, `VIDEO_REPO`, `VIDEO_REPO_TOKEN` (yoki `CLOUDINARY_URL`).
- Yechim: status-agent repo Secrets'ni to'ldirish, so'ng "Status joylash" ni qo'lda ishga tushirish. Qizil qadam matni aniq sababni ko'rsatadi.

## 2. Apex_Agent_Gemini / Signal va chorlov Reels — qisman (7/13 xato)
- Ehtimoliy sabab: `signal_reels.py` da `t.me/s/...` sahifasi ochilmasa `return 1` (tarmoq/429), yoki Instagram token xatosi.
- Yechim: yiqilgan run'ni ko'rish. Tarmoq bo'lsa kutish kifoya. Token bo'lsa `IG_ACCESS_TOKEN` yangilanadi.
- Ixtiyoriy: sahifa ochilmaganda `return 0` — sabab tasdiqlanmagani uchun o'zgartirilmadi.

## 3. inbox-agent / Tuzatuvchi — ❌ (soxta)
- 44 ta ishga tushish, 0 xato. Shart bajarilmagan job `skipped` bo'ladi, panel buni ❌ deb ko'rsatadi.
- Ixtiyoriy: health skriptida `skipped` ni xato deb sanamaslik.

Kod o'zgartirilmadi.
