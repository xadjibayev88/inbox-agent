# Hook — 20261216-s1508-safar-1 (Safar AI, polyak tili, «Ishga kirish»)

Qoida: ekranda ≤ 4 so'z, birinchi 1 soniyada o'qiladi, ovozsiz tushunarli. Voilà/Go Topic elementlari yo'q, narx aytilmaydi.
So'zlar `apps/safar-ai/src/data/course-pl.ts` dan tekshirildi (umowa, wypłata, zmiana, urlop, nadgodziny, stawka — hammasi bor).
Baho: 1–5 (to'xtatish kuchi / aniqlik / ilovaga bog'liqlik / haqqoniylik).

| # | Ekran matni | Nima ko'rinadi | To'xt. | Aniq. | Ilova | Haqq. | Jami |
|---|---|---|---|---|---|---|---|
| 1 | «Umowa nima?» (2 so'z) | Qidiruv satriga kursor «umowa» yozadi, so'z katta sarlavhaga aylanadi | 4 | 4 | 3 | 5 | 16 |
| 2 | «Shartnomada shu 6 so'z» (4) | Ro'yxat kartasi ochiladi, 6 ta nuqta yonadi | 3 | 4 | 4 | 5 | 16 |
| 3 | «Polshada ishlaysizmi? Umowa» (3) | 1-kadrda katta «Polshada ishlaysizmi?», ostida kursor «umowa» yozadi | 4 | 5 | 3 | 5 | 17 |
| 4 | «Imzolashdan oldin o'qing» (3) | Shartnoma sahifasi, «umowa» so'zi belgilanadi, darsdagi izoh ko'rinadi | 3 | 3 | 3 | 5 | 14 |
| 5 | «Maosh = wypłata» (2 so'z + belgi) | Faol nuqtali ro'yxatda juft ochiladi: wypłata / maosh | 3 | 4 | 4 | 5 | 16 |

## Tanlangan: 3 — «Polshada ishlaysizmi? Umowa»

Nega:
- Eng yuqori ball (17). «Polshada ishlaysizmi?» auditoriyani 1-soniyada ajratadi (identity hook, trends #20), «umowa» esa yozilayotgani ko'rinadi, ya'ni harakat o'rtasidan boshlanadi.
- Ovozsiz tushunarli: savol o'zbekcha, polyakcha so'z kursor bilan yozilib, nimaligi aniq. Keyingi sahna (~1.2 s) «Shartnomada shu 6 so'z» (4 so'z) va ro'yxat ochiladi, shu bilan 2-variantning va'dasi ham saqlanadi.
- «5 ta so'z bilishingiz kerak» ochilishi ortiqcha ishlatilgan (hooks.md), shuning uchun raqam birinchi kadrda emas, ikkinchisida.
- Haqqoniy: yolg'on va'da, narx, qo'rqitish yo'q. Faqat kurs ma'lumotidagi so'zlar.
- Nemis (Arbeitsvertrag) promosidan farqi: til polyakcha, format — so'zlar ro'yxati.

Izoh: 1-kadrda 2 so'z + «umowa» (kursor yozayotgan) = ekranda 3 so'z, ≤ 4 chegarasida. Natija o'lchanmagan (Instagram stats yo'q); 1 variant bilan hukm qilmang, 1 va 3 ni A/B qilish mumkin.
