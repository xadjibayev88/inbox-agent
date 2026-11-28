# Hook'lar — 20261128-s2206-gotopic-1 (Go Topic, «Birga o'qing», karaoke-o'qish)

Asos: `brain/hooks.md` (Go Topic bo'limi, 6-band karaoke-matn; 4-band problem-first), `brain/trends.md` C.13, `brain/script-brain.md` (ekran matni ≤ 4 so'z, ovozsiz tushunilsin), `apps/gotopic/brand.md`, `apps/gotopic/MOTION.md` (birinchi 1 s da katta so'z yoki kursor bosishi; Hangul — Noto Sans KR).
`brain/learnings.md` da hali statistika yo'q, shuning uchun ballar taxminiy (bank va qoidalarga tayanadi, o'lchangan natija emas).

Hammasi 0–1 s ichida ko'rinadi, ≤ 7 so'z (aslida ≤ 4), yolg'on va'da yo'q: video 15 s, bitta gap o'qitiladi, "tez o'rganasiz" deb va'da qilinmaydi.

## 5 variant

| # | Ekrandagi matn | Nima ko'rinadi (0–1 s) |
|---|---|---|
| 1 | **Birga o'qing** | Qorong'i fon, markazda koreyscha gap; bo'g'inlar bittadan pop bilan binafsha-pushti yonadi, ostida romanizatsiya. |
| 2 | **Bu gapni o'qiy olasizmi?** | Katta Hangul gap, sarlavha tepada; birinchi bo'g'in darhol yonib o'qishni boshlaydi, ostida romanizatsiya paydo bo'ladi. |
| 3 | **K-drama gapini birga o'qing** | Hangul gap karaoke-uslubida yonadi; pastda o'zbekcha tarjima yozila boshlaydi. |
| 4 | **Bo'g'inma-bo'g'in o'qing** | Gap harflarga bo'linadi (niqobli matn), har bo'g'in zarbda o'z joyiga tushib yonadi. |
| 5 | **Yongan bo'g'inni o'qing** | Faqat bitta bo'g'in yonib turadi, kursor unga bosadi, so'ng keyingisi yonadi. |

## Baholash (1–5)

| # | To'xtatish kuchi | Aniqlik (ovozsiz) | Ilovaga bog'liqlik | Haqqoniylik | Jami /20 |
|---|---|---|---|---|---|
| 1 | 3 | 4 | 5 | 5 | 17 |
| 2 | 5 | 4 | 4 | 5 | **18** |
| 3 | 4 | 4 | 4 | 4 | 16 |
| 4 | 3 | 3 | 4 | 5 | 15 |
| 5 | 3 | 3 | 4 | 5 | 15 |

Izohlar:
- 1: eng aniq va ilova g'oyasiga (Go Topic #6) mos, lekin ko'rsatma-uslub, savoldek tortmaydi.
- 2: savol tomoshabinni sinovga chorlaydi, ekrandagi begona Hangul esa to'xtatadi (bank 4-band «problem-first» mantig'i). Va'da kichik va videoda bajariladi: romanizatsiya ko'rinadi, o'qiy oladi.
- 3: auditoriyaga (K-drama muxlislari) yaqin, lekin "K-drama gapi" degani videodagi gap haqiqatan drama iborasi bo'lishini talab qiladi; tekshirib bo'lmasa haqqoniylik tushadi (4).
- 4: "bo'g'inma-bo'g'in" uzun va qiyin o'qiladi, birinchi sekundda ma'nosi 1-5 ga qaraganda zaif.
- 5: sirli, lekin ovozsiz kontekst kam; nega "yongan" ekani birinchi soniyada tushunarsiz.

## Tanlangan: 2 — «Bu gapni o'qiy olasizmi?»

Nega:
1. Eng yuqori ball (18/20), to'xtatish kuchi eng baland: tomoshabin Hangul'ga qarab o'zini sinaydi.
2. Ovozsiz tushunarli: savol + koreyscha gap + yonayotgan bo'g'in, hammasi ekranda.
3. Ilovaga bog'liq: karaoke-o'qish, romanizatsiya va tarjima aynan ilova kursidagi gaplar (88 dars, 264 gap, brand/job.json).
4. Haqqoniy: video savolga javob beradi, gapni bo'g'inma-bo'g'in o'qitadi. Hech qanday vaqt yoki natija va'dasi yo'q.

## Joriy etish (ssenariy/motion uchun)
- 0.0–1.0 s: savol (Unbounded 800+, 4 so'zdan ko'p emas) tepada; Hangul gap (Noto Sans KR 900) markazda, birinchi bo'g'in pop bilan yonadi. Zarbga tushadi.
- 1.0–3.0 s: ikkinchi bit «Birga o'qing» (variant 1 matni) — savoldan keyin chaqiruv bo'lib keladi; bo'g'inlar ketma-ket yonadi, ostida romanizatsiya, so'ng o'zbekcha tarjima.
- Gap: oddiy, haqiqiy salomlashuv iborasi ilova kursidan olinsin (masalan, 안녕하세요) — kursdagi aniq gap va tarjimasini ilovadan tekshirib oling; to'qilgan tarjima qo'yilmasin.
- Raqamlar faqat brand/job.json dan (88 dars, 264 gap). "Bepul" yoki narx hookda yo'q.
- Ranglar: tungi palitra (`#0B0D24`, `#B49CFF`, `#FF8FD0`); yonayotgan so'z pushti, XP — oltin. Bitta palitra.

## Ehtiyot
- A/B uchun zaxira: 1-variant (17 ball) — video tanasi bir xil, faqat birinchi ~3 s almashadi. Natija chiqqach `brain/learnings.md` ga yoziladi.
