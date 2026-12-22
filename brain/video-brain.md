# Video miyasi (2-menejer jamoasi o'qiydi va to'ldiradi)

Har video oldidan to'liq o'qiladi. Har video tugagach 2-menejer «Darslar» bo'limiga 1–3 ta yangi dars qo'shadi
(takrorini emas, eskirganini almashtirib). Fayl ≤ 120 qator.

## Ishlab chiqarish qoidalari (tasdiqlangan)
- Sahna faqat `window.seek(t)` dan hisoblanadi; `office/lib/motion.js` dagi vositalardan foydalan (prujina, easing, kursor, yozish, niqob, shisha).
- Har sahnada kamida bitta ko'rinadigan harakat; 0.5 s dan ortiq qotib turmaydi (sekin push-in yoki suzish).
- Ilova ikonkasi va haqiqiy funksiya nomlari ekranda bo'lsin (`apps/<repo>/public/icon-512.png`).
- Loop video bo'lsa — oxirgi kadr birinchisiga piksel-piksel teng.
- Ovoz: kesish va urilishlar musiqa zarbiga (BPM dan hisobla); whoosh — o'tish, click/pop — bosish, success — natija.

## Taqiqlar (sifat nazoratidan o'rganilgan)
- Ichi bo'sh telefon/karta/shisha panel — doim ichiga haqiqiy UI (so'z, tugma, raqam) qo'y. (2026-11-28, Go Topic)
- Matn boshqa element ortida qolmasin; sarlavha va kartani bir vaqtda bir joyga qo'yma. (2026-11-28, «Hori» yozuvi)
- Izohsiz yozuv yo'q («2 → 6» emas, «TOPIK 2 → 6»).
- Kadrning > 60% bo'sh fon / faqat rangli dog' bo'lmasin.
- Bir kadrda ≤ 4 so'z sarlavha (brief nima desa o'sha).

## Yaxshi ishlagan usullar
- Voilà: bildirishnoma → ikonka ekranni to'ldiradi → dars → so'z plitalari javobga uchadi → olov raqami (ref-14) — egasiga yoqadigan tuzilma.
- Kursor bilan bosish (tugma 0.95 ga siqilib qaytadi) va matn yozilishi — har videoda ishonchli ishlaydi.
- Bitta shisha shakl sahnadan sahnaga morf bo'lib o'tishi — o'tishlarni bog'laydi.

## Darslar
- 20261213: 20261213: 15 harfli «Kayfiyatingizni» Unbounded'da 112 px da sig'maydi — uzun so'zni 84 px qil, qisqalarini 112 px qoldir.
- 20261213: 20261213: Tayyor o'xshash ish (taom) scene.html ni nusxalab ma'lumot va vaqtni almashtirish tez va xavfsiz: preview birinchi urinishda o'tdi.
- 20261213: Ro'yxat qatorlarida nofaol bandlar nomini 0.5 xiraligida doim ko'rsat — nomsiz shisha qator «bo'sh panel» deb rad etiladi.
- 20261213: Halqa plitkalari kamida 420×150 px, Hangul ≥54 px bo'lsin — kichik plitkalar bilan sanagich sahnasi bo'sh ko'rinadi.
- 20261213: Kontakt varaq qadami (1.79 s) 1.2 s lik kartalarni o'tkazib yuboradi: nazoratchiga 4.4 s va 19.0 s kadrlarini alohida ber.
- 20261214: Qator ichidagi `.a` (absolute) elementga `right` bersang `left:auto` ham yoz, aks holda Hangul nom ustiga tushadi.
- 20261214: Halqa plitkalari ro'yxat sahnasi so'nishidan keyin (≥10.75 s) boshlansin va gorizontal radius ≤270 px (plita 420 px) — aks holda chetdan chiqadi va qator ustidan o'tadi.
- 20261214: 12 elementni 4 guruh × 3 qator qilib, 3 ta qator elementini qayta ishlatish — kontakt varaqda o'qiladi va tez quriladi.
- 20261216: 5 plitkali halqada plitka ≤340 px va gorizontal radius 300 px bo'lsin — pastki ikki plitka (54°/126°) aks holda bir-biriga tegadi; halqani deyarli aylantirma (0.04 rad/s), sanagichni markazdan 60 px pastga tushir.
- 20261216: Tayyor o'xshash ish (yil-12-soz) scene.html ni nusxalab ma'lumot va vaqtni almashtirish yana tez ishladi: preview 1 tuzatishdan keyin o'tdi.
- 20261207: 20261216: A-Z to'r markazini panel markazidan hisobla (7 ustun: 141 + i·133 da panel 60..1020) — aks holda o'ng ustun (G, N, U) chetdan chiqadi.
- 20261207: 20261216: Nazoratchi o'tish paytidagi kadrni (sanagich oralig'i, nuqta sakrashi) xato deb rad etadi: unga 1.79 s qadam formulasi bilan birga «sahna boshi kadri» ekanini ayt.
- 20261216: Sarlavha (3 qator, 104–112 px) ostiga kiritish maydonini qo'ysang, u so'nggi qator bilan to'qnashadi: maydonni sarlavha tagidan ≥100 px pastga (≥880 px) qo'y; bo'sh maydonga doim placeholder («Kun: 1–31») yoz.
- 20261216: 9 bosqichli ro'yxatni qatorlar o'rniga 9 nuqta (faol nuqta 1.35×) + bitta katta 3D karta qilish kontakt varaqda o'qiladi; nuqtalar keyin halqaga uchib o'tib sahnalarni bog'laydi.
- 20261216: Loop: logo 19.65 dan so'nib, xira Hangul faqat 19.88 dan chiqsin — aks holda oxirgi kadrda ular ustma-ust tushadi.
- 20261208: Kutish holatidagi karta («?» + bo'sh ma'no joyi») yarim bo'sh ko'rinadi: ma'no joyiga xira placeholder («ma'nosi?») qo'y.
- 20261208: Bir xil 3.4 s sikl (yozish → bosish → 3-2-1 → karta) 4 so'zni tez va bashorat qilinadigan qiladi; mazmun massivdan keladi, bitta card(k, lt) funksiyasi yetadi.
- 20261217: Xira Hangul'ni telefon orqasiga markazga qo'yma — sarlavha yoki sanagich ustiga tushadi: sarlavha bilan telefon oralig'iga (kichik, ~130 px) qo'y.
- 20261217: 4 plitkali halqada plitka ≤400 px va gorizontal radius ≥250 px bo'lsin — 450 px plitkalar yig'ilganda bir-birini yopadi.
- 20261217: Telefon ichidagi kartalar (maqsad, liga) ≥500 px balandlikda va ichida qo'shimcha qatorlar (xira bot qatorlari, yozuv) bo'lsa, nazoratchi «bo'sh panel» demaydi; bosish kursorini tugma yozuvidan pastroqqa qo'y.
- 20261221: 20261221: Bir sahnaning ichiga boshqa sahnada kerak bo'ladigan element (halqa plitkalari) qo'yma — sahna o'chganda u ham yo'qoladi; umumiy elementni ildizga chiqar.
- 20261221: 20261221: Harf qatori uchun har harfga ikki uya (tartibsiz + to'g'ri) va niqob bilan almashtirish ishonchli ishladi; Hangul'ni Latin qator ostiga (≥250 px pastga) qo'y, aks holda ustma-ust tushadi.
- 20261222: Loop hook sarlavhasiga kirish niqobi qo'yma: t=0 kadrida u yashirin qoladi va hook ko'rinmaydi; sarlavha doim ko'rinsin, faqat plitalar harakatlansin.
- 20261222: Halqa chiplarini sarlavha qatori (y 780–1020) dan tashqarida (burchak 60/120/240/300°) tut va chip eni matndan hisoblansin (≥380 px uzun «@do'stingiz» uchun).
- 20261222: 10 katakli to'r (2×5, katak 460×210), faol katak gradient va Hangul+ma'no bilan, qolganlari faqat xira raqam — 0.76 s ritmda kontakt varaqda o'qiladi.
