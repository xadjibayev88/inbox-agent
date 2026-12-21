# Hook variantlari — 20261221-gotopic-1 (Go Topic, ism-izoh)

Manba: job.json, apps/gotopic/brand.md, MOTION.md, brain/hooks.md (ismim 182 144 -> hozir 201 392; "Ismingiz koreyscha qanday?" #1), brain/script-brain.md (ekran <=4 so'z; hookda raqam/sanagich so'z hisobiga kiradi), brain/learnings.md (interaktivning o'zi yetarli emas: 5 variant o'rtacha 1 168; ism-izoh 12-17 rejada edi, ishlab chiqarilmagan).

Ball: 1-5. TK = to'xtatish kuchi, AN = aniqlik (ovozsiz), IL = ilovaga bog'liqlik, HQ = haqqoniylik.

| # | Ekrandagi matn (so'z) | Nima ko'rinadi | TK | AN | IL | HQ | Jami |
|---|---|---|---|---|---|---|---|
| 1 | «Ismingiz?» + 이름 (2) | Qorong'i fonda katta Unbounded «Ismingiz?», yonida Noto Sans KR 이름. Atrofda tartibsiz harflar (M D N A I ...) aylanib, zarbda tartibga tushadi va koreyscha ism (마디나) bo'lib yig'iladi. Harflar doimiy scale/rotate qilmaydi: niqobdan chiqadi, keyin qotadi | 5 | 5 | 4 | 5 | 19 |
| 2 | «Ismingiz koreyschada qanday?» (3) | Kursor kirib «Madina» yozadi, Enter bosiladi, harflar bo'linib 마디나 bo'ladi | 4 | 5 | 4 | 4 | 17 |
| 3 | «Ismingiz? Izohga yozing» (3) | Katta «Ismingiz?», pastda shisha pill «Izohga yozing», izoh belgisini kursor bosadi | 4 | 5 | 3 | 5 | 17 |
| 4 | «Bu harflar nimaga aylanadi?» (4) | Aralash lotin harflari, ularning tagida bo'sh Hangul katakchalari ㅇ ㅁ ㅅ | 4 | 3 | 3 | 5 | 15 |
| 5 | «Madina = 마디나» (2) | Ism chap tomonda, o'ng tomonda Hangul niqob ortidan ochiladi, keyin Jasur va Dilnoza | 3 | 5 | 4 | 4 | 16 |

Izoh:
- #1: so'rov ("Ismingiz?") shaxsiy, javob videoda ochiladi (hook savol ochsin, javob keyin: hooks.md qoidasi). Eng yuqori ko'rish bergan 12-03 ismim formati bilan bir xil o'q. Tartibsiz harf -> ism = «yashirin xabar ochilishi» (job.json, trends B.7). 이름 ovozsiz ham "koreyscha" deb o'qitadi.
- #2: eng aniq, lekin ilmoq 1-kadrda kursor yozishiga tayanadi; learnings.md da «Ilmoq» (kursor yozadi) formati 313-377 ko'rish bergan, shuning uchun TK pastroq.
- #3: CTA hookda: brain/hooks.md «izohga yoz» yakunga tegishli deb ajratadi, hook emas.
- #4: ovozsiz tushunish past, sirli, lekin ism haqida ekanini aytmaydi.
- #5: javobni darhol beradi, savol ochmaydi: qiziqish kam.

## Tanlangan: #1 «Ismingiz?» + 이름 (jami 19/20)

Nega:
1. Ikki so'z, ekran hisobi <=4 ga katta zaxira bilan sig'adi; sanagich/raqam yo'q.
2. Ovozsiz tushunarli: so'rov + koreyscha yozuv + harflardan ism yig'ilishi.
3. Ilovaga bog'liq: Hangul yozuvi (Go Topic mazmuni); Hori AI ustoz oxirida ko'rsatiladi.
4. Haqqoniy: faqat "ismingizni yozib beramiz" izoh javobi; harflar almashishi vizual effekt, ilovada funksiya deb ko'rsatilmaydi.

## Haqqoniylik ogohlantirishlari (ssenariy va tavsif uchun)
- Ilovada alohida «ism -> Hangul» ekrani YO'Q. Videoda uni ekran sifatida ko'rsatma va tavsifga «ilovada ism konvertori bor» deb yozma. Ko'rsatiladigan yagona ilova ichi sahna: Hori AI ustoz (Tutor) chati, unga ism yoziladi va u javob beradi. Tutor aynan shu so'rovga to'g'ri javob berishi kafolatlanmagan: ssenariydan oldin real chat orqali tekshir, javobni videoga ekran yozuvi sifatida ol.
- Namuna ismlar faqat fakt-tekshiruvchi tasdiqlagandan keyin: taxminiy yozilish Madina = 마디나, Jasur = 자수르, Dilnoza = 딜노자 (tasdiqlanmagan; grep'da ilova kodida Hangul varianti topilmadi, game.ts da faqat lotin ismlar ro'yxati bor). Brief manbasiga «transkripsiya, rasmiy ism emas» deb yoz.
- AZIZ takrorlanmaydi (12-20); faqat ism, familiya/sana yo'q.
- Hook natijasi kafolat emas: ismim 201 392 va boshqa ism varianti 56 / 1 311 farq sababi noma'lum; 1 kunda baholanadi, 1000 dan pastini nusxalama.
- Tutor/ism so'rashni «hamma ismni to'g'ri yozadi» deb va'da qilma; izohga javobni biz yozamiz.
