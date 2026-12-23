# Hook variantlari — voila-1 (Quloq tuzog'i: la mer / la mère)

Ball: 1–5. T = to'xtatish kuchi, A = aniqlik (ovozsiz), I = ilovaga bog'liqlik, H = haqiqiylik. Jami /20.

| # | Ekrandagi matn (≤4 so'z) | Nima ko'rinadi (1-soniya) | T | A | I | H | Jami |
|---|---|---|---|---|---|---|---|
| 1 | **Dengizmi? Onami?** | Qorong'i fon, ikki shisha plita: «la mer» va «la mère», ikkisida bir xil ovoz to'lqini pulslanadi | 5 | 4 | 3 | 5 | **17** |
| 2 | Bu ikki so'z bir xil | «la mer» va «la mère» yonma-yon, orasida «=» belgisi zarbda chiqadi | 4 | 4 | 3 | 5 | 16 |
| 3 | Qaysi biri dengiz? | Ikki plita, kursor ikkisi orasida ikkilanadi, dinamik belgisi yonadi | 4 | 3 | 3 | 5 | 15 |
| 4 | LA MER = LA MÈRE? | Katta Unbounded yozuv, «=» da harflar bo'linib ikki so'zga ajraladi | 4 | 3 | 3 | 5 | 15 |
| 5 | Quloq sinovi | «Tinglash mashqi» kartasi katta, kursor bosadi, Vivi quloq tutadi | 3 | 2 | 5 | 5 | 15 |

## Tanlangani: №1 «Dengizmi? Onami?» (17/20)
- Nega: eng qisqa (2 so'z), savol shaklida (ilmoq emas, tomoshabin o'zi javob izlaydi), ma'no darrov tushuniladi: dengiz va ona o'zbekchada hamma biladigan so'zlar, ovozsiz ham juft ko'rinadi. Raqam yo'q, shuning uchun ekran so'zi hisobi 2 (jami ≤4; learnings: hookdagi raqam hisobga kiradi).
- Ilovaga bog'liqligi kamroq (3) bo'lgani uchun 2-sahnada kursor «Tinglash mashqi» kartasini bosadi (Practice.tsx da shu nom bor) — bog'lanish 3–4 s da hosil bo'ladi.
- Zaxira: №2 (agar №1 da «ona» so'zi noaniq o'qilsa).
- Izoh/ko'rish mexanikasi (learnings: sozingiz 10,4%): oxirgi CTA «1 yoki 2 — izohga yozing» + «saqlab qo'ying»; hookning o'zi unga tayyorlaydi (ikki variant).

## Haqiqiylik va tekshiruv
- la mer (dengiz) va la mère (ona): ikkalasi [la mɛʁ] — bir xil talaffuz. vert (yashil) va verre (shisha): ikkalasi [vɛʁ]. Fakt-tekshiruvchi tasdiqlasin.
- Kursda `la mère` bor (course.ts:183, dict/a1.ts:27, «ona»); `le verre` bor (course-ext.ts:10687). `la mer` va `vert` lug'atda topilmadi — brief'da «o'zimiz yozdik» deb belgilansin.
- Hookda «hamma adashadi» kabi foiz yoki kafolat yozilmaydi (yolg'on va'da yo'q).
- Tinglash mashqi ilovada bor (src/screens/Practice.tsx). Mashqda aynan shu juftlar borligi tekshirilmadi — ekranda «mashqda shu juftlar» deb da'vo qilmang, mashq namoyishi sifatida ko'rsating.

## Eslatma
- Bank (brain/hooks.md) bo'yicha Voila raqami yo'q: bu hook sinov, natija o'lchanmagan. Go Topic'da interaktiv savol (ismim, sozingiz) eng yaxshi ishlagan, lekin 12-21 variantlari <1000 — ko'chirish natijani kafolatlamaydi.
