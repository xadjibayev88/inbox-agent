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
- 2026-11-28: ishchilarni fonda ishga tushirma — sessiya tugaganda ular ham o'ladi (run_in_background: false).
- 2026-11-28: sifat nazoratini kamida 2 marta o'tkaz; 3-tekshiruvni tashlab ketma.
- 20261129: Preview kadrlari t = 0.15 + i·(dur−0.3)/11 da olinadi (18 s da oxirgisi 17.85, 18.0 emas): nazoratchiga aniq vaqtlarni ber, aks holda loop morfi o'rtasini «yakun kartasi» deb xato topadi.
- 20261129: Shaffoflik/scale animatsiyasi bor elementga katta box-shadow qo'yma — qatlam chegarasida to'rtburchak qirra chiqadi; o'rniga element ichida ::before radial-gradient halo ishlat.
- 20261129: Musiqa BPM ni kadr-rejissyoridan OLDIN o'lcha (bu trek nightfall-future-bass = 100 BPM, zarb 0.6 s); taxminiy 120 BPM to'ri kesishlarni musiqadan ajratib qo'ydi.
- 20261129: Canvas'da oldindan chiziladigan kartalar (offscreen sheet) faqat `document.fonts.load` dan keyin yasalsin, aks holda fallback shrift muhrlanib qoladi.
- 20261129: Ichki chizish funksiyalari (orb, glow) ota qatlamning shaffofligiga ko'paytirilsin — aks holda so'nib ketgan karta ichidagi shar «arvoh» bo'lib qoladi.
- 20261129: SFX vaqtini fayl boshi emas, eng baland nuqtasi (peak) hodisaga tushadigan qilib qo'y; 3 s dan uzun success/whoosh keyingi sahnaga oshib ketadi.
