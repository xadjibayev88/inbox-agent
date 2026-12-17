# Brief — 20261208-s1748-voila-1 (Voilà!, «Yozilganidek o'qilmaydi»)

Uzunlik: 18.0 s, 9:16, 30 fps. Hook: tanlangan #1 (hooks.md, 19). Fon `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0` (har sahnada bitta so'z/harf), matn `#EEF0FF`. Shrift: Unbounded (sarlavha), Onest (UI). Harflar qimirlamaydi (doimiy scale/rotate yo'q) — faqat kirish/chiqish niqobi va chizib o'chirish.
Ovoz: har video ovozli (memory.md): «Qo'qonlik smmchi Yusufxon», `office/voice.py`; matni `voice.txt` da (2-menejer yozadi), fransuzcha so'zlarni ovoz o'qimaydi — ularni ilovaning tinglash tugmasi sasi/SFX bilan almashtirib, ovoz faqat o'zbekcha qismni aytadi. Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (past ovozda).
Format: curiosity-gap (kecha-bugungi «oy», «Vivi kuladi», «5 bosqich» dan boshqa); har sahnada bitta so'z, 3 marta takrorlanadigan ritm: yoziladi → kursor bosadi → jim harf chizilib o'chadi.

## Sahnalar

| # | s | Nima ko'rinadi | MOTION usuli | Ekrandagi so'z (≤4) | O'tish | Ovoz (media/sfx/...) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.5 | Qorong'i fon, katta Unbounded savol niqobdan ochiladi, «o'qilmaydi» ostida pushti chiziq | Niqobli va kinetik matn | Yozilganidek o'qilmaydi (2) | Savol yuqoriga suriladi, o'rtaga «sept» yoziladi | whoosh/whoosh-velocity-383019.mp3 (0.0); pop/soft-pop-sfx-433612.mp3 (0.6) |
| 2 | 1.5–3.5 | Shisha karta: «sept», ostida «yetti»; kursor kirib karta ustidagi tinglash tugmasini bosadi, tugma nur bilan yonadi | Kursor bilan UI + Shisha pill va nur | sept · yetti (2) | Tugma bosiladi, karta siqiladi (0.95) | click/mouse-click-290204.mp3 (2.6); pop/ui-pop-sound-316482.mp3 (2.7) |
| 3 | 3.5–5.2 | «sept» dagi p pushti bo'ladi va ustidan chiziq chiziladi, so'z qolgan harflarga yig'iladi | Niqobli va kinetik matn | p jim (2) | Karta chapga uriladi, keyingi o'ngdan | success/success-340660.mp3 (3.7); whoosh/simple-whoosh-382724.mp3 (5.0) |
| 4 | 5.2–7.0 | Karta: «beaucoup», ostida «ko'p»; kursor tinglash tugmasini bosadi | Kursor bilan UI + Shisha pill va nur | beaucoup · ko'p (2) | Bosish, karta siqiladi | click/confirm-tap-394001.mp3 (5.8); pop/pop-402324.mp3 (5.9) |
| 5 | 7.0–8.8 | Oxirgi «p» chizilib o'chadi, harflar yig'iladi | Niqobli va kinetik matn | p jim (2) | Urilish: karta yuqoriga, keyingisi pastdan | success/success-340660.mp3 (7.3) |
| 6 | 8.8–10.6 | Karta: «huit», ostida «sakkiz»; kursor tinglash tugmasini bosadi | Kursor bilan UI + Shisha pill va nur | huit · sakkiz (2) | Bosish | click/ui-sound-270349.mp3 (9.4); pop/pop-402324.mp3 (9.5) |
| 7 | 10.6–12.2 | Birinchi «h» chizilib o'chadi | Niqobli va kinetik matn | h jim (2) | Uchala karta kichrayib 3 qatorli ro'yxatga yig'iladi (morf) | success/success-340660.mp3 (10.8); whoosh/swoosh-014-383768.mp3 (12.0) |
| 8 | 12.2–14.4 | Ro'yxat: sept / beaucoup / huit, jim harflar pushti va chiziqli; faol nuqta biridan boshqasiga sakraydi (zarbda) | Faol nuqtali ro'yxat | sept beaucoup huit (3) | Ro'yxat shisha izoh pufagiga yig'iladi | click/ui-sound-270349.mp3 (13.0, 13.5, 14.0) |
| 9 | 14.4–16.4 | Shisha pufak, ichida yoziladigan satr; yonida Vivi mushugi (faqat maskot) | Shisha pill va nur + Logo morfi (boshi) | Qaysi so'zda adashdingiz? (3) | Vivi shari Voilà! logosiga morf | notify/happy-message-ping-351298.mp3 (14.6); scifi/shine-6-268910.mp3 (16.1) |
| 10 | 16.4–18.0 | Toza logo kartasi `public/icon.svg`, ostida «Izohga yozing» va havola; oxirgi kadr fon rangida 1-kadrga ulanadi | Logo morfi | Izohga yozing (2) + voila-fr.up.railway.app (1) = 3 | — | scifi/benkirb-shine-1-268902.mp3 (16.5, past) |

Texnikalar: Kursor bilan UI, Niqobli va kinetik matn, Faol nuqtali ro'yxat, Shisha pill va nur, Logo morfi (5 xil, MOTION.md). Sakrovchi easing yo'q; har sahnada sekin push-in.

## Manba va tekshiruv
- «sept» = yetti, «huit» = sakkiz: `apps/Salut/src/data/course.ts` 366–367 (dars u4l2 «Necha yoshdasan?»). «beaucoup» = ko'p: course.ts 534. Uchala so'z A1 kursida bor.
- Jim harflar (sept dagi p, beaucoup dagi p, huit dagi h) — fransuz imlosining umumiy qoidasi; kursda alohida yozilmagan, shuning uchun ekranda faqat chizish, transkripsiya yoki «sababi» yozilmaydi (hooks.md #3 rad etildi).
- Tinglash tugmasi: README «Talaffuz: brauzerning fransuzcha ovozi, sekin tinglash rejimi» — videoda faqat bosish va ovoz belgisi ko'rsatiladi, ovoz sifati va'da qilinmaydi.
- Vivi faqat maskot (Super/«bepul» va'dasi yo'q). Narx yozilmaydi (49 000 / 69 000 ziddiyati). «Qaysi so'zda adashdingiz?» — o'yin chaqirig'i, ilova funksiyasi emas.
- Ekranda ≤4 so'z har sahnada (sanagich/yorliq hisobga olingan).
