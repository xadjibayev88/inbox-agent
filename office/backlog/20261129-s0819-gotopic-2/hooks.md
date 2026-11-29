# Hook variantlari — 20261129-s0819-gotopic-2 (Go Topic, 17 s)

Manba: job.json g'oyasi, brand.md, MOTION.md, brain/hooks.md (Go Topic #4), brain/script-brain.md darslari.
Koreyscha faqat `apps/gotopic/src/data/topik.ts` dagi savoldan: «저___ 학생이에요.», variantlar 는 / 은 / 를 / 에, to'g'ri «는», izoh: «unlidan keyin «는», undoshdan keyin «은»».
Ballar 1–5: T = to'xtatish kuchi, A = aniqlik (ovozsiz), I = ilovaga bog'liqlik, H = haqqoniylik.

| # | Ekrandagi matn (≤ 4 so'z) | Nima ko'rinadi | T | A | I | H | Jami /20 |
|---|---|---|---|---|---|---|---|
| 1 | «Adashtirasizmi? 은 · 는» | Qorong'i fon, juda mayda 은 va 는, kamera tez zoom qiladi | 4 | 4 | 4 | 5 | 17 |
| 2 | «Qaysi biri to'g'ri?» | Ilovadagi savol «저___ 학생이에요.» + 4 variant; kursor kirib keladi, zoom bilan kattalashadi | 4 | 5 | 5 | 5 | **19** |
| 3 | «3 savol. Nechta topasiz?» | Sanagich 1/3, birinchi savol kartasi ochiladi | 3 | 4 | 4 | 5 | 16 |
| 4 | «Hamma shu yerda adashadi» | Savol kartasi, xato variant silkinadi | 4 | 3 | 2 | 2 | 11 |
| 5 | «Bu xatoni qilmang» | 은 va 는 qizil/yashil belgi | 3 | 3 | 2 | 4 | 12 |

Izohlar
- 4: «hamma» isbotlanmagan umumlashma (haqqoniylik 2); savol ko'rinmasa ilova ko'rinmaydi.
- 5: ogohlantirish ohangi, brend ohangiga («dadil, quvnoq») kam mos; savol/ilova 1-kadrda yo'q.
- 3: raqam va'dasi videoda bajariladi (sanagich 1→3, 3 ta savol), lekin birinchi kadrda mavzu noaniq.
- 1: job.json ilmog'iga eng yaqin, lekin mayda matn ovozsiz va tez ko'rilsa o'qilmasligi mumkin; «harf» so'zi ishlatilmadi (은/는 aslida harf emas, qo'shimcha).

## Tanlangan: 2 — «Qaysi biri to'g'ri?» (19/20)

Nega
- Birinchi kadrdayoq haqiqiy TOPIK uslubidagi savol ko'rinadi: ovozsiz ham «tanlash kerak» deb tushuniladi, ilova funksiyasi (grammatika mashqi) ilmoqning o'zida.
- Savol so'zi tomoshabinni o'ylashga majbur qiladi; qo'rqitish yo'q, yolg'on va'da yo'q.
- Va'da videoda bajariladi: aynan shu savol hal qilinadi — xato variant silkinadi, to'g'ri «는» yonadi, izoh chiqadi (unlidan keyin «는», undoshdan keyin «은»), keyin yana 2 savol (sanagich 1→3), oxirida Hori logoga morf.
- Job.json'dagi zoom g'oyasi saqlanadi: kadr savolning mayda 은 / 는 variantlariga zoom qilib ochiladi (MOTION.md: kursor bilan UI, niqobli matn, faol nuqtali ro'yxat).

Ijro eslatmalari
- Hook matni 0–2.5 s turadi (≥ 2 s), keyin kursor birinchi javobni bosadi; matn ≤ 4 so'z, MOTION.md bo'yicha Unbounded, Hangul Noto Sans KR.
- Koreyscha savol, variantlar va izoh matni aynan topik.ts'dan olinadi; 2- va 3-savol ham o'sha fayldan tanlanadi (o'zi to'qilmaydi).
- «Hamma/hech kim», «10 soniya», «tez» kabi isbotlanmagan va'dalar ekranga qo'yilmasin. «Hali adashtirasizmi?» kabi savol faqat tavsifda.
- «Harf» deb emas, «variant/belgi» deb yoz (은/는 — qo'shimcha).
- Eslatma: MOTION.md o'qildi; ranglar/vaqt qiymatlari faqat u yerdan olinadi, bu fayl vizual dizayn belgilamaydi.
