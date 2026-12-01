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
- 20261129: 20261129: Shaffofligi 0 ga tushgan elementning backdrop-filter blur'i so'nmaydi va «arvoh» to'rtburchak qoladi — blur radiusini ham kirish progressiga ko'paytir.
- 20261129: 20261129: Preview 12 kadri (qadam ≈1.61 s) yakuniy logo kartasini (16.8–17.7) o'tkazib yuboradi — nazoratdan oldin final renderdan logo kartasi kadrini (masalan 17.15) alohida chiqarib ko'r.
- 20261129: 20261129: Shar→logo morfida shar 0.4 s davomida ≥700 px bo'lib tursin va yakun matni morf bilan birga chiqsin, aks holda o'tish kadri >60% bo'sh fon bo'ladi.
- 20261129: Kursor bosishidan chiqadigan ovoz halqasi shisha pill orqali ko'rinib, matnni kesadi: ring() ga matn/pill to'rtburchaklarini evenodd clip bilan kesib tashlash parametrini ber.
- 20261129: Chat sahnasida javob pufagi kech chiqsa kadrning pastki yarmi bo'sh qoladi: pufak skeletini (ikonka + «gapirmoqda» ustunchalari) oldindan qo'y, matnni zarbda yoz; oldingi javobni tepada chat tarixi qilib qoldir.
- 20261129: office/mix.py SFX ni qirqmaydi va fade bermaydi: uzun fayllar (typing 24 s, success 3 s) kerakli joydan oshib ketadi — qisqa fayl tanla yoki mix.py ga trim qo'shilsin.
- 20261201: 20261201: trek boshi kicksiz ambient bo'lishi mumkin — kadr-rejissyoridan oldin drop vaqtini o'lchab, cues.json ga `music_ss` yoz (mix.py endi qo'llaydi).
- 20261201: 20261201: «arvoh kvadrat» sababi blur emas, fondagi deko Hangul harfi (ㅁ) bo'lishi mumkin — avval deko elementlarni tekshir.
- 20261201: 20261201: ro'yxat sahnasida bandlarni boshidan katta (balandlik ≥130, shrift ≥60) va vertikal markazda qo'y — aks holda 3 tekshiruvda ham «bo'sh fon» chiqadi.
