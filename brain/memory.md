# Miya — Claude memory'dan ko'chirilgan (2026-11-28)

Ofis har ish oldidan shuni o'qiydi. Yangi bilim `brain/learnings.md` ga yoziladi.

## 🎙 OVOZ (egasining buyrug'i, 2026-12-02)
- Har bir video **ovozli**: **VoiceLab** (voicelab.uz, egasi 2026-12-25: «Ovozni voicelab da qil»), o'zbekcha erkak ovozi, Sardor emas, hamma videoda bitta ovoz. Kalit: Secrets `VOICELAB_API_KEY`. Zaxira: ElevenLabs («Qo'qonlik smmchi Yusufxon»), faqat kaliti bo'lsa. Tartib: `office/prompts/video.md` 0-qadam, `office/voice.py`.
- Harflar/matn qimirlamaydi (doimiy scale/rotate yo'q) — egasi rad etgan.
- Videolar bir xil bo'lmasin: har kuni boshqa format; har 2-video — ilova ichidagi haqiqiy ekran yozuvi (vazifa bajarilayotgani) telefon maketida.

## 🎯 MAQSAD (egasining buyrug'i, 2026-12-02) — barcha rejalar shunga bo'ysunadi
- **@gotopic.uz: 31-dekabrgacha 1000+ obunachi** (2-dekabrda 128). Har video **10 000+ ko'rish** maqsadi.
- **Nima ishladi (Instagram, 2-dekabr holati):**
  | Video | Format | Ko'rish |
  |---|---|---|
  | «Tug'ilgan oyingizni toping» (20261201-gotopic-oy) | interaktiv «o'zingni top» | **5 019** |
  | «K-POP tinglaysiz-u, so'zlarini tushunmaysizmi?» | K-pop | **3 340** |
  | «사랑 · 괜찮아 ma'nosini bilasizmi?» (K-pop so'zlari) | K-pop so'zlari | **1 811** |
  | «Seul 23:47 — Bitta so'z butun oilani jim qoldirdi» | K-drama hikoya | 352 |
  | «Hangulda atigi 24 harf» | o'quv fakt | 173 |
  | «Hori AI qo'ng'iroq qilmoqda» | funksiya reklamasi | 161 |
- **Qaror:** Go Topic videolarining **kamida 70 foizi** shu uch yo'nalishda bo'ladi:
  1. **Interaktiv «o'zingni top»** (tug'ilgan oy/kun/ism harfi → koreyscha ism, K-pop guruhdagi o'rning, K-drama qahramoning; «izohda yoz» chaqiruvi). Eng kuchli format — har kuni kamida 1 ta.
  2. **K-pop**: mashhur qo'shiqlardagi so'z va iboralar (사랑, 괜찮아, 보고 싶어, 화이팅…), «qo'shiqda eshitgansiz, ma'nosi nima?», fandom so'zlari. Qo'shiq audiosi va guruh logotiplari ishlatilmaydi (mualliflik huquqi) — faqat so'z va ma'no.
  3. **K-drama**: dramalarda eng ko'p eshitiladigan iboralar (오빠, 대박, 미안해, 사랑해), «drama ko'rasizu shu so'zni bilmaysiz», qisqa hikoya-sahna. Drama kadrlari va aktyor rasmlari ishlatilmaydi.
- Funksiya reklamasi va quruq o'quv faktlar (161–173 ko'rish) — haftasiga 1 tadan ko'p emas.
- **Ilmoq qoidasi:** 1-soniyada savol yoki «toping/bilasizmi» + katta koreyscha so'z; 3-soniyagacha javob va'da qilinadi; oxirida izoh yoki saqlash chaqiruvi («izohda oyingizni yozing», «saqlab qo'ying»). Bu izoh va saqlashni oshiradi, Instagram esa shu bilan ko'proq odamga ko'rsatadi.
- **Chastota:** Go Topic kuniga 3 ta Reels (12:30, 17:00, 20:30 Toshkent), Voilà kuniga 2 ta (shu ishlagan formatlarning fransuzcha varianti: «tug'ilgan oyingizga mos fransuzcha so'z», fransuz qo'shiqlari/filmlaridagi iboralar).
- Har kuni analitik eng ko'p ko'rilgan 3 ta videoni aniqlaydi va boshliq ertangi rejada **eng yaxshisining 2 ta yangi variantini** qo'yadi (bir xil format, boshqa so'z/mavzu). 48 soatda 1 000 ko'rishdan past format 1 haftaga to'xtatiladi.
- UI kadrlar va ilova ekranlari uchun `.claude/skills/ui-ux-pro-max` skilli ishlatiladi (rang, tipografiya, kompozitsiya tekshiruvi) — ilovaning `MOTION.md` va `brand.md` qoidalari ustun.

## Ilovalar
- **Voilà!** — fransuz tilini o'zbek tilida o'yin kabi o'rgatadi, Vivi AI ustoz (mushuk maskot), A1 → C2. Repo `xadjibayev88/Salut`. Sayt https://voila-fr.up.railway.app, bot https://t.me/VoilaAi_bot, Instagram @voila_ai.uz. Darslar bepul, Super 69 000 so'm/oy.
- **Go Topic** — koreys tilini o'zbek tilida o'rgatadi, Hori AI ustoz (yo'lbars), Hangul → TOPIK 6, 30 000 so'z. Repo `xadjibayev88/gotopic`. Sayt https://gotopic.up.railway.app, bot https://t.me/GoTopicUz_bot, Instagram @gotopic.uz.
- **Safar AI** — chet elda ishlash va yashash uchun tillar (nemis, ingliz, rus, yapon, polyak, fransuz) o'zbek tilida, AI ustoz bilan; maskot Samolyotcha. Repo `xadjibayev88/safar-ai`. Sayt https://safar-ai-production-e24b5fdc.up.railway.app, bot https://t.me/SafarAiUzBot, Instagram @safar_ai.uz. Brend: `apps/safar-ai/brand.md`, `MOTION.md`. Narx aytilmaydi.
- Har ilovaning `MOTION.md` (ranglar, shrift, vaqt, harakat qoidalari) va `brand.md` si bor — har videodan oldin to'liq o'qiladi.

## Video uslubi (egasining talabi, 2026-11-27/28)
- Oddiy grafika va slayd-shou yo'q. Og'ir motion-dizayn effektlari va kuchli o'tishlar, egasi yuborgan namunalardan.
- Namunalar kadrlari: `media/motion-examples/ref-*.jpg` (har ikkala repoda, README bilan). Eng yoqqani: ref-14 uslubi — bitta funksiya uchun 15 s reklama: ekrandagi bildirishnoma, ilova ikonkasi ekranni to'ldiradi, dars, so'z plitalari javobga uchadi, olov 364→365, dars yo'li, so'z barabani, «Seriyani saqla!», maskot va logo.
- Yoqmagani: CSS'da chizilgan noutbuk ichidagi tekis matnli «POV» videolar.
- Ilovaning o'z ikonkasi va haqiqiy funksiyalari/ekranlari imkon qadar ko'p ko'rsatilsin; uzunroq video ham mumkin.
- Umumiy usullar: kursor bilan UI (bosish, yozish, belgilash), 3D perspektivada suzuvchi UI kartalar, sarlavha atrofida aylanadigan halqa, niqobli/kinetik matn, shisha pill va gradient nur, oxirida logo kartasi.
- Har yangi namuna video eslab qolinadi va qayta ishlatiladi.

## Ovoz
- SFX to'plami: `media/sfx/` (click, pop, whoosh, notify, scifi, typing, success, error, music). Whoosh — o'tish, click/pop — bosish, notify — bildirishnoma, success — natija. `other/clash-royale-king-cry.mp3` ishlatilmaydi (mualliflik huquqi).
- Musiqa har videoga mos, kesishlar zarbga tushadi.

## Prompt kutubxonasi
- `brain/prompt-library/` — prompt-motion.com dan 239 ta video prompt (`README.md` jadvali, `prompts.json`). Video uchun mosini tanlab, ilovaga moslash va qaysi prompt olinganini yozish kerak.
- Product-film skill (Remotion mahsulot videolari) ham bor, lekin ofis HTML + seek(t) usulida ishlaydi.

## Joylash jadvali (oldingi kelishuv)
- Har ilovaga kuniga 2 tagacha Reels: 12:30 (tushlik) va 20:00 (kechki eng faol vaqt), Toshkent vaqti.
- Tavsif: qisqa ilmoq, 2–4 qator foyda, chaqiruv («havola profilda»), 6–10 ta xeshteg. Original audio qoldiriladi.

## Qat'iy qoidalar
- Pul sarflanmaydi. Fayllar o'chirilmaydi. Faqat haqiqiy faktlar (narx, funksiyalar — brand.md va INSTAGRAM.md dan). Raqib nomlari ishlatilmaydi.
