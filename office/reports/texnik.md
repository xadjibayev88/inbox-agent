# Texnik hisobot (2026-12-16)

**Asosiy muammo:** status-agent / Status joylash — 24 soatda 10/10 yiqilgan, 253 soatdan beri muvaffaqiyatsiz.

- Yiqilish joyi: `joyla.yml` → "Agentni ishga tushirish" (`python agent.py --now`), exit code 1.
- Sabab (taxmin, log o'qilmadi): tashqi omil, kod xatosi emas. Ehtimol Instagram uzoq muddatli tokeni (60 kun) tugagan. Boshqa variantlar: `IG_ACCESS_TOKEN`, `VIDEO_REPO_TOKEN` yoki `CLOUDINARY_URL` yaroqsiz.
- Tuzatish: kodda xato topilmadi, hech narsa o'zgartirilmadi.
- Egasi qilishi kerak: run logida "Instagram API xatosi ..." qatorini ko'rish; token tugagan bo'lsa Meta'dan yangi uzoq muddatli token olib `IG_ACCESS_TOKEN` secret'ini yangilash.

**Ikkinchi darajali (tekshirilmadi):** Apex Reels 10 xato (ehtimol shu token), Tuzatuvchi 1 xato, Ofis 1 xato — hozir ishlayapti.

**Xulosa:** Status joylash Instagram token/secret muammosi tufayli to'xtagan; logni ko'rmasdan aniq tasdiqlab bo'lmaydi.
