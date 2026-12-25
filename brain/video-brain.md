# Video miyasi (2-menejer jamoasi o'qiydi va to'ldiradi)

Har video oldidan to'liq o'qiladi. Har video tugagach 2-menejer «Darslar» bo'limiga 1–3 ta yangi dars qo'shadi
(takrorini emas, eskirganini almashtirib). Fayl ≤ 120 qator.

## Ishlab chiqarish qoidalari (tasdiqlangan)
- **Doim 3D studiya (egasi 2026-12-25: «videolar juda oddiy», «har doim shu usulda»):** `kino.json` + `office/kino/QOLLANMA.md`. Oldingi kunning ishidan nusxa olinmaydi: muhit, sahnalar tartibi va ilmoq turi har safar boshqa (`tekshir.py` rad etadi). Pastdagi `scene.html` haqidagi darslar faqat zaxira usul uchun.
- Eski usulda sahna faqat `window.seek(t)` dan hisoblanadi (`office/lib/motion.js`).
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
- 20261222: Loop hook sarlavhasiga kirish niqobi qo'yma: t=0 kadrida u yashirin qoladi; sarlavha doim ko'rinsin, faqat plitalar harakatlansin.
- 20261222: Halqa chiplarini sarlavha qatoridan (y 780–1020) tashqarida tut va chip eni matndan hisoblansin.
- 20261222: 10 katakli to'r (2×5), faqat faol katak Hangul+ma'no bilan, qolganlari xira raqam — 0.76 s ritmda kontakt varaqda o'qiladi.
- 20261223: 20261223: Faol bo'lmagan plitaga faqat nuqta qo'yma — xira tartib raqami (1, 2, 3) ham qo'y, nazoratchi «ichi bo'sh» demaydi.
- 20261223: 20261223: Kursorni yuborish tugmasining ikonkasidan ≥45 px pastroqqa qo'y (u ikonkani yopadi).
- 20261223: 20261223: Sarlavhasiz qatorlar sahnasida (3.4–9.0 s) yuqori yozuvni Unbounded 80 px qil va y≈420 ga tush — kichik yozuv tepani bo'sh qoldiradi.
- 20261223: 20261223: Glass pill matni (56–68 px) pill eniga sig'masa kesiladi: pill enini matn uzunligidan hisobla (≥ matn + 300 px) yoki matnni 56 px qil; kengayishda ham tekshir.
- 20261223: 20261223: 3 qatorli ro'yxatni 320 px balandlikda y≈640 dan boshlash kadrni to'ldiradi (260 px/y 560 da pastki 60% bo'sh qoladi).
- 20261223: 20261223: Tayyor o'xshash ish (gotopic-1) scene.html dan boshlash — preview 1 tuzatishda o'tdi.
- 20261224: Pill eni matndan kichik bo'lsa matn kesiladi: pillni kengayish/kichrayishda ham eni ≥ matn + 300 px tut; kichraytirishni eni bilan emas, scale bilan qil.
- 20261224: 3 qatorli ro'yxatni y≈640 dan 300 px balandlik, 60 px oraliq bilan qo'ysang kadr to'ladi; telefon ichidagi statistika plitalarini 370 px balandlikda qil.
- 20261224: 20261224: Oldingi kun scene.html dan boshlash tez ishladi; ovoz kaliti yo'q bo'lsa vaqtlarni brief jadvalidan ol.
- 20261225: 20261225: Savol/javob ritmi (3 qator, 3.6 s sikl) uchun oldingi kun scene.html dan boshlash va P=[savol, javob, keyingi] massivi yetadi; faol qatorga «ma'nosi?» placeholder qo'yilsa panel bo'sh ko'rinmaydi.
- 20261225: 20261225: Savol pillida 3 nuqta (so'nuvchi) + matn 40 px, pill eni 940 px — matn kesilmaydi; javob paytida pillni yashirib, qatorga «javob · emas» ni bitta qatorda yoz.
