# Hook variantlari — 20261207-s1558-voila-1 (Voilà!, «tug'ilgan oy» formati)

Asos: brain/hooks.md (Go Topic «o'zingni top» 5 019, ishonch o'rtacha-past), script-brain darsi 20261207 (savol alohida sahna, variantlar boshqa sahnada), MOTION.md (1-soniyada katta so'z yoki kursor bosishi, kadrda 1-4 so'z, Unbounded, bitta pushti so'z).
Ball: 1-5. T = to'xtatish kuchi, A = aniqlik (ovozsiz), I = ilovaga bog'liqlik, H = haqiqiylik.

| # | Ekran matni (so'z) | Nima ko'rinadi | T | A | I | H | Jami |
|---|---|---|---|---|---|---|---|
| 1 | **Tug'ilgan oying qaysi?** (3) | Qorong'i `#0B0D24` fon, katta Unbounded savol, «oying» pushti chiziq bilan; 0.8 s da 12 oy to'ri pastdan suzib kiradi | 5 | 5 | 4 | 5 | 19 |
| 2 | **Oyingni tanla** (2) | Darhol 12 oy to'ri, kursor kirib bitta oyni bosadi (tugma 0.95 ga siqiladi) | 4 | 5 | 4 | 5 | 18 |
| 3 | **Oyingga fransuzcha so'z** (3) | Oy nomi bosiladi, shisha kartada fransuzcha so'z ochiladi | 4 | 4 | 5 | 3 | 16 |
| 4 | **Oyingni yoz — so'zing** (4) | Katta matn, ostida izoh qatori yoziladi, keyin oy to'ri | 4 | 3 | 3 | 5 | 15 |
| 5 | **Fransuzcha oying qanday?** (3) | Oy nomi fransuzchaga aylanadi (masalan mars), harflar bo'linib almashadi | 4 | 4 | 5 | 5 | 18 |

Izoh: #3 H=3 chunki «oyingga» so'z oyga shaxsan mos degan ma'no beradi, ilovada esa mos so'z tanlash yo'q (kursdagi oy nomlari/so'zlari). #4 A=3 chunki «yoz» qayerga ekani ovozsiz tushunilmaydi (CTA oxirga qoladi).

## Tanlangan: #1 «Tug'ilgan oying qaysi?»

Nega:
- Eng yuqori jami (19) va yagona 5/5/…/5 to'xtatish va aniqlik: 5 019 ko'rishli «Tug'ilgan oyingizni toping» formatining to'g'ridan-to'g'ri fransuzcha varianti, savol shaxsiy ("o'zi" haqida), ovozsiz ham tushuniladi.
- Savol alohida sahna (0-0.8 s), 3 so'z, katta Unbounded: 1-soniyada o'qiladi. Variantlar (12 oy to'ri) keyingi sahnada, shuning uchun ≤4 so'z saqlanadi.
- Va'da faqat videoda bajariladigan narsa: oy tanlanadi, fransuzcha so'z ko'rsatiladi. «Sizga mos», «taqdir» kabi yolg'on va'da yo'q.
- #2 qisqaroq, lekin savol emas (izoh signali kuchsizroq); #5 yaxshi zaxira A/B uchun.

## Ijro eslatmalari (boshliq/rejissyor uchun)
- Ekran matni: sahna 1 «Tug'ilgan oying qaysi?»; sahna 2 oy to'ri (matn yo'q yoki oy nomlari yorlig'i, ≤4 so'z hisobi); sahna 3 kartada so'z + o'qilishi + ma'no.
- Fransuzcha so'zlar faqat `apps/Salut/src/data/course-ext.ts` dan (oy nomlari bor: janvier ... décembre; qatorlar 5706-5844, brief'ga manba yoz). Ilovada oy nomi «le janvier» shaklida; reklamada «janvier» (artiklsiz) ishlatsang, brief'da belgila. O'zbekcha ma'no ham kursdan.
- Har oyga «mos» alohida so'z bog'lansa, bu hazil/o'yin ekanini brief'da belgila (funksiya va'dasi emas). Eng xavfsiz: oy nomining o'zi yoki kursdagi mavsum/bayram jumlasi.
- Vivi mavzusi: oxirida Vivi aytadi, Super belgisi kerak emas (faqat so'z o'qilishi). «Bepul» va'dasi Viviga bog'lanmasin.
- Oxirida «Izohda oyingizni yozing» CTA, hook bilan sarlavha emas. Hashteg ≤5. Narx yozilmaydi (49 000 / 69 000 ziddiyati).
- Kursor bilan UI, faol nuqtali ro'yxat, kinetik matn, shisha pill, logo morfi (job.json texnikalari) MOTION.md ga mos.
