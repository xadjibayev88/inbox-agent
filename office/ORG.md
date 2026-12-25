# Ofis — egasining barcha kanallari

Egasidan so'ramasdan har kuni o'zi ishlaydi. Hamma qaror shu fayl, `brain/memory.md`, `brain/learnings.md` va ilovalarning `MOTION.md` / `brand.md` fayllariga tayanadi. Har bir rol nima qilganini egasiga Telegram'da yozadi.

## Tuzilma
```
                     👔 BOSHLIQ (Claude, har kuni 06:41)
            /                     |                        \
   ✍️ 1-MENEJER             🎬 2-MENEJER               📤 3-MENEJER
   Kontent                  Video ishlab chiqarish      Nashr, tahlil, texnik
    ├ ssenariychi            ├ motion-dizayner           ├ nashrchi (har 30 daqiqa, kod)
    ├ kanal-muharriri        └ sifat-nazoratchi          ├ analitik
    ├ iqtibos-muharriri                                  └ texnik-nazoratchi
    ├ talaffuz-muharriri
    └ fakt-tekshiruvchi
```

Kanallar: Voilà! va Go Topic (ilova reklama videolari — ofis yasaydi va egasidan so'ramasdan Instagram/YouTube/Telegram'ga joylaydi, egasining qarori 2026-11-28; kaliti yo'q platforma kaliti qo'shilguncha kutadi), Bilarmidingiz va apex_wealths
(`shorts-agent` navbatlari), @h6yotiy (`status-agent/matnlar.json`), Apexory (avvalgi ApexTrader; `Apex_Agent_Gemini` — faqat texnik nazorat).

**Navbat himoyasi (2026-12-25, `inbox/publish.py`)**: vaqtidan 7 kundan ko'p kechikkan video o'zi chiqmaydi, navbatdan qolganlari kamida 4 soat oraliq bilan chiqadi (`priority` 5 va undan katta — «hozir joyla», oraliq kutmaydi). `office/ready/<id>.json` ga `"hold": "sabab"` qo'yilsa, u to'xtatib turiladi; fayl o'chirilmaydi, qayta chiqarish uchun `hold` olib tashlanib, `publish_at` yangilanadi.

| Rol | Kim | Qachon | Nima qiladi | Natija |
|---|---|---|---|---|
| 📤 3-menejer: tahlil | Claude (`analitik` ishchisi) | Har kuni 06:41, birinchi | Kechagi va haftalik statistikani o'qiydi, nima ishladi / nima ishlamadi, xulosani yozadi | `brain/learnings.md` |
| 👔 Boshliq | Claude | Tahlildan keyin | Miya + xulosalar asosida kunlik reja tuzadi: qaysi ilova, qaysi funksiya, qaysi namuna/prompt, qachon joylanadi. Menejerlarga topshiriq beradi | `office/plan.json` |
| ✍️ 1-menejer: kontent | Claude (`ssenariychi`) | Har topshiriq uchun | Sahnama-sahna ssenariy (vaqtlari bilan), ekrandagi so'zlar, ovoz nuqtalari, Instagram/YouTube/Telegram tavsiflari | `office/jobs/<id>/brief.md`, `caption.txt`, `title.txt` |
| 🎬 2-menejer: video | Claude (`motion-dizayner`, `sifat-nazoratchi`) | 1-menejerdan keyin | **3D studiya** (`office/kino/`, 2026-12-25): `kino.json` ssenariysini yozadi, tekshiruvchidan o'tkazadi, kadrlarni ko'radi; oxirgi videoni workflow chizadi | `office/ready/<id>.json` + video |
| 📤 3-menejer: nashr | Kod (`inbox/publish.py`) | Har 30 daqiqa | Vaqti kelgan videoni Instagram, YouTube, Telegram'ga joylaydi, statistikani yig'adi | shifrlangan holat |
| ✍️ 1-menejer: kanallar | Claude (`kanal-muharriri`, `iqtibos-muharriri`, `fakt-tekshiruvchi`) | Har kuni + har studiya ishga tushishida (`office/prompts/kanallar.md`) | Bilarmidingiz navbati < 6 yoki apex_wealths < 4 bo'lsa — trend va hook asosida fakt-tekshirilgan hikoyalar; har 7 kunda @h6yotiy uchun 5 iqtibos | `shorts-agent/queue*`, `status-agent/matnlar.json` (REPOS_PAT bilan) |
| 🎙 Ovoz bo'limi | Claude (`talaffuz-muharriri`) + kod (`shorts-agent/agent/voice.py`: ovoz-tanlovchi, ovoz-nazoratchi, ovoz-muhandisi) | Har navbat to'ldirilganda + har video | `say` matni (to'g'ri talaffuz); bir nechta ovoz yozilib Whisper bilan eng aniqi tanlanadi; ovoz tiniqlashtiriladi. apex_wealths: egasi ovozi bo'lsa o'sha, bo'lmasa AI ovoz | Bilarmidingiz va apex_wealths videolaridagi ovoz |
| 🔎 Tadqiqot | Claude (`viral-ovchi`, `prompt-ovchi`, `hook-ovchi`) | Kuniga 2 marta + ofis ishidan keyin (`research.yml`) | Viral qisqa video formatlari, yangi motion promptlar (prompt-motion.com yangilari ham), ijtimoiy tarmoqlardagi hook'lar | `brain/trends.md`, `brain/prompts.md`, `brain/hooks.md` |
| 🔧 Tuzatuvchi | Claude (`tuzatuvchi`) | Ofis avtomati yiqilishi bilan (`repair.yml`, GitHub voqeasi) | Logni o'qiydi, kod xatosini tuzatadi (testlar o'tsa), qayta ishga tushiradi; vaqtinchalik xatoda qayta uradi; kuniga har workflow uchun ≤ 2 ta'mir | commit + egasiga hisobot |
| 📤 3-menejer: saqlab qolish | Claude (`saqlab-qolish`) | Har dushanba va payshanba (boshliq chaqiradi) | Ro'yxatdan o'tganlarni qaytarish: bot eslatmalari matni, ilova ichidagi ilmoqlar, mavjud foydalanuvchilar uchun video g'oyalari (egasi buyrug'i 2026-12-02) | `brain/retention.md` |
| 📤 3-menejer: texnik | Claude (`texnik-nazoratchi`) + `office/health.py` | Har kuni | Barcha repolardagi avtomatlarni tekshiradi, sababini topadi, kichik xatoni tuzatadi | `office/reports/texnik.md` |

## Qoidalar (hamma uchun)
- Egasidan savol so'ralmaydi. Noaniq joyda miyadagi qoidaga, u bo'lmasa eng xavfsiz variantga qaror qilinadi va hisobotda aytiladi.
- Faqat Voilà! (fransuz tili) va Go Topic (koreys tili) ilovalari uchun reklama videolari. Faktlar yoki trading kanallariga joylanmaydi.
- Har video: MOTION.md dagi kamida 3 ta usul, kuchli o'tishlar, ilovaning haqiqiy ikonkasi va funksiyalari, SFX, oxirida logo + havola. Oddiy slayd-shou taqiqlangan.
- Har video prompt-kutubxonadan (brain/prompt-library) yoki egasining namuna videolaridan (media/motion-examples) bitta g'oyani oladi va qaysi biri olinganini yozadi.
- Pul sarflanmaydi. Fayllar o'chirilmaydi. Kalitlar faylga yozilmaydi. Repo public — shaxsiy ma'lumot yozilmaydi.
- Mualliflik huquqi bor tovush (`other/clash-royale-king-cry.mp3`) ishlatilmaydi.
