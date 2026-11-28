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

## Darslar (har videodan keyin)
- 2026-11-28: ishchilarni fonda ishga tushirma — sessiya tugaganda ular ham o'ladi (run_in_background: false).
- 2026-11-28: sifat nazoratini kamida 2 marta o'tkaz; 3-tekshiruvni tashlab ketma.
