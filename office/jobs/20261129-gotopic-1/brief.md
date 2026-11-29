# Brief — 20261129-gotopic-1 (Go Topic, 18 s, 9:16)

**G'oya:** «Hori xatomni topdi» — foydalanuvchi gapida kelishik xatosi, Hori do'stona kinoya bilan tuzatadi va o'zi kulib yuboradi (HAZIL: kulish — maskot animatsiyasi, funksiya va'dasi emas) → TOPIK mashq kartasi, to'g'ri javobga bosiladi → bo'lim paneli → «Hangul va 35 bo'lim» → Hori logoga morf.
**Funksiya:** Hori AI ustoz (Super): imlo/kelishik/hurmat shakllarini tekshirish; TOPIK grammatika mashqlari.
**Manbalar:** ref-4 (bo'lim paneli), prompt-library `anas0ra-e57aea` (maskot reklamasi), trend A.3 «My tutor is roasting me» + U12 (biroz qo'lda qilingan harakat); hook Go Topic #10, tanlangan variant 1 (`hooks.md`).
**Musiqa:** `media/sfx/music/` dan yengil, quvnoq trek (ovoz-rejissyor tanlaydi); kesishlar zarbga, 13.0 s da riser, 14.4 s cho'qqi.
**Palitra:** faqat ilova palitrasi (`#0B0D24`, `#12153A`, `#B49CFF`, `#FF8FD0`, oltin `#FFD23F` faqat mukofot uchun). Shriftlar: Unbounded, Onest, Noto Sans KR.

## Koreyscha matn (faqat `scripts/korean-course-data.py` dan)
- Xatoli gap: «커피**가** 마셔요.» — to'g'risi `("커피를 마셔요.", "Qahva ichaman.")` (405-qator, «을/를 — tushum kelishigi»); romanizatsiya: *keopireul masyeoyo.* Xatoli variant kursda yo'q — ataylab yasalgan xato, kartada tuzatilgani ko'rsatiladi.
- Mashq kartasi savoli: «___ 마셔요.» variantlar: 커피를 / 커피가 / 커피는; to'g'ri: 커피를. (Mashq matni shu kurs qoidasidan; ilovadagi 96 savolning aynan biri deb **aytilmaydi**.)
- Raqamlar: faqat «35 bo'lim» (README). «24/7» va «TOPIK savollari soni» ekranga yozilmaydi (tasdiqlanmagan).

## Sahnalar

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'zlar | O'tish | Ovoz |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.2 | Qorong'i fon, kursor kirib chatga «커피가 마셔요.» yozadi, Enter. Sarlavha niqob ortidan chiqadi | 1. Kursor bilan UI + 5. Niqobli matn | Hori xatomni topdi | Kesish zarbda | `typing/`, `click/` |
| 2 | 1.2–3.2 | Hori pufagi zarb bilan tushadi; xatoli **가** pushti halqa bilan belgilanadi, ostida «를» ko'tariladi: «커피를 마셔요.» / *keopireul masyeoyo.* | 5. Kinetik matn | Kelishik xatosi | Pufak zarbda | `notify/`, `pop/` |
| 3 | 3.2–5.0 | Hori yo'lbarsi kartada o'zini tutib turolmay kuladi (qo'lda chizilgan, biroz notekis harakat — U12); burchakda **Super** belgisi (3.2–10.0) | 6. Shisha pill (Super) | Hori kuladi | Sakrab chiqadi | `pop/` |
| 4 | 5.0–7.4 | Karta 20° egilib suzadi: TOPIK mashq kartasi «___ 마셔요.» 3 variant; kursor 커피를 ga bosadi, karta yashil/oltin yonadi | 1. Kursor bilan UI + 2. 3D suzuvchi ekran | To'g'ri javobni bosing | Karta kameraga uchadi | `click/`, `success/` |
| 5 | 7.4–10.0 | Bo'lim paneli (ref-4): chap tomonda Intro / Muammo / Yechim / Boshlash; faol nuqta ketma-ket sakraydi, oxirgisida to'xtaydi | 4. Bo'lim paneli (faol nuqtali ro'yxat) | Muammo → Yechim | Nuqta keyingi sahnaga sakraydi | `click/` ×3, riser 13.0 da |
| 6 | 10.0–13.0 | Sarlavha «Hangul» atrofida 35 ta kichik bo'lim kartasi halqa bo'lib aylanadi; hisoblagich 0 → 35 | 3. Sarlavha atrofidagi halqa | Hangul va 35 bo'lim | Halqa ichkariga yig'iladi | `success/` (cho'qqi 14.4) |
| 7 | 13.0–16.6 | Halqa sharga yig'iladi, shar Hori yo'lbarsiga, so'ng Go Topic logosiga morf bo'ladi (HAZIL: Hori yana kulib ko'z qisadi) | 8. Logo morfi | (toza morf) | Morf | `whoosh/` |
| 8 | 16.6–18.0 | Logo kartasi `#0B0D24` fonda: `public/icon.svg`, «Darslar bepul · gotopic.up.railway.app». Oxirgi kadr 1-kadr qorong'iligiga ulanadi | 8. Logo morfi (yakun) | Darslar bepul | — | `scifi/` |

Usullar: 1, 2, 3, 4, 5, 6, 8 (job.json dagi 5 usulning hammasi bor). Har sahna 1.4–3.6 s: 6- va 7-sahnada morf/halqa doim harakatda (qotish ≤ 0.5 s).

## Faktlar (tekshirilgan)
- Kurs: **35 bo'lim**, Hangul → TOPIK 6 (README, brand.md). Lug'at 30 000 so'z (bu videoda ishlatilmaydi).
- Hori — Super funksiyasi: imlo, kelishik, hurmat shakllarini tekshiradi; **talaffuz va'dasi yo'q**. Narx ko'rsatilmaydi.
- TOPIK mashqlari mavjud (96 grammatika savoli, README) — raqam ekranga qo'yilmaydi.
- Hori'ning kulishi — hazil animatsiyasi, funksiya emas (brief'da belgilandi).
- Havola: https://gotopic.up.railway.app
