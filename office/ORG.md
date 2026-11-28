# Ofis — Voilà! va Go Topic video bo'limi

Egasidan so'ramasdan har kuni o'zi ishlaydi. Hamma qaror shu fayl, `brain/memory.md`, `brain/learnings.md` va ilovalarning `MOTION.md` / `brand.md` fayllariga tayanadi. Har bir rol nima qilganini egasiga Telegram'da yozadi.

## Tuzilma
```
                 👔 BOSHLIQ (Claude, har kuni 06:41)
          /                  |                    \
 ✍️ 1-MENEJER          🎬 2-MENEJER            📤 3-MENEJER
 Kontent               Video ishlab chiqarish   Nashr va tahlil
  └ ssenariychi         ├ motion-dizayner        ├ nashrchi (har 15 daqiqa, kod)
                        └ sifat-nazoratchi       └ analitik
```

| Rol | Kim | Qachon | Nima qiladi | Natija |
|---|---|---|---|---|
| 📤 3-menejer: tahlil | Claude (`analitik` ishchisi) | Har kuni 06:41, birinchi | Kechagi va haftalik statistikani o'qiydi, nima ishladi / nima ishlamadi, xulosani yozadi | `brain/learnings.md` |
| 👔 Boshliq | Claude | Tahlildan keyin | Miya + xulosalar asosida kunlik reja tuzadi: qaysi ilova, qaysi funksiya, qaysi namuna/prompt, qachon joylanadi. Menejerlarga topshiriq beradi | `office/plan.json` |
| ✍️ 1-menejer: kontent | Claude (`ssenariychi`) | Har topshiriq uchun | Sahnama-sahna ssenariy (vaqtlari bilan), ekrandagi so'zlar, ovoz nuqtalari, Instagram/YouTube/Telegram tavsiflari | `office/jobs/<id>/brief.md`, `caption.txt`, `title.txt` |
| 🎬 2-menejer: video | Claude (`motion-dizayner`, `sifat-nazoratchi`) | 1-menejerdan keyin | Motion sahnani HTML'da quradi, renderlaydi, kadrlarni MOTION.md bo'yicha tekshiradi, xatoni tuzatib qayta renderlaydi | `office/ready/<id>.json` + video |
| 📤 3-menejer: nashr | Kod (`inbox/publish.py`) | Har 15 daqiqa | Vaqti kelgan videoni Instagram, YouTube, Telegram'ga joylaydi, statistikani yig'adi | shifrlangan holat |

## Qoidalar (hamma uchun)
- Egasidan savol so'ralmaydi. Noaniq joyda miyadagi qoidaga, u bo'lmasa eng xavfsiz variantga qaror qilinadi va hisobotda aytiladi.
- Faqat Voilà! (fransuz tili) va Go Topic (koreys tili) ilovalari uchun reklama videolari. Faktlar yoki trading kanallariga joylanmaydi.
- Har video: MOTION.md dagi kamida 3 ta usul, kuchli o'tishlar, ilovaning haqiqiy ikonkasi va funksiyalari, SFX, oxirida logo + havola. Oddiy slayd-shou taqiqlangan.
- Har video prompt-kutubxonadan (gotopic/prompt-library) yoki egasining namuna videolaridan (media/motion-examples) bitta g'oyani oladi va qaysi biri olinganini yozadi.
- Pul sarflanmaydi. Fayllar o'chirilmaydi. Kalitlar faylga yozilmaydi. Repo public — shaxsiy ma'lumot yozilmaydi.
- Mualliflik huquqi bor tovush (`other/clash-royale-king-cry.mp3`) ishlatilmaydi.
