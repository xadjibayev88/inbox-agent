# Texnik hisobot — 2026-11-28

Ikkala muammo ham kod xatosi emas. Jadvallar to'g'ri yozilgan, lekin GitHub `schedule` ni o'z vaqtida ishga tushirmayapti. Hech narsa o'zgartirilmadi.

## 1. inbox-agent / Inbox (xabarlar) — 4 soat ishlamagan
- `inbox.yml` da 48 ta cron qatori bor (har 30 daqiqada), workflow `active`.
- Sabab: repo bugun 08:29 UTC da yaratilgan. Hozircha faqat qo'lda (`workflow_dispatch`) ishga tushirilgan 8 ta run bor, `schedule` run yo'q. Yangi repoda GitHub jadvalni kechikib yoqadi yoki tashlab yuboradi.
- Xavf: default branch `ccr-fc013c7c-skmvcg`, `main` yo'q. Schedule faqat default branchdagi workflow'dan ishlaydi. Branch o'chirilsa yoki default almashsa, jadval to'xtaydi.
- 08:57 UTC dagi bitta xato (run 46128214272) logi o'chib ketgan, sababi noma'lum. Keyingi runlar muvaffaqiyatli.
- Qo'lda ishga tushirish urinishi ruxsat tizimi tomonidan rad etildi, qayta urinilmadi.
- Tavsiya: Actions tabida "Inbox (xabarlar)" ni bir marta "Run workflow" bilan ishga tushirish. 1–2 soatda schedule run chiqmasa, `main` branch yaratib, uni default qilish.

## 2. Xm-Forex / Telegram bot — 11 soat ishlamagan
- `telegram-bot.yml` active, 24 ta cron qatori. Oxirgi runlar hammasi `success`.
- Sabab: GitHub jadvalni tashlab yuboryapti, real chastota kuniga ~2–3 marta (~8–12 soat). Bu tashqi cheklov, kodda qo'shimcha qiladigan narsa yo'q.
- `health.md` dagi "har 3 soatda" mezoni haqiqiy chastotadan qattiq.
- Tavsiya: tezroq javob kerak bo'lsa, tashqi cron (`workflow_dispatch` chaqiradigan) ishlatish, lekin token kerak, shuning uchun qo'shilmadi.

## Eslatma
Xm-Forex'dagi "Kunlik Reels" va "Telegram kunlik post" 11-10 dan beri to'xtatilgan, oxirgi commit ularni xato hisoblamaydi.
