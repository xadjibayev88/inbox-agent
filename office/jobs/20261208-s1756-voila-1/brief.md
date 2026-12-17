# Brief — 20261208-s1756-voila-1 (Voilà!, «Bugun sizga fransuzcha belgi»)

Uzunlik: 18.0 s, 9:16, 30 fps. Hook: tanlangan #2 «Birini tanlang» (hooks.md, 18). Fon `#0B0D24`, kartalar `#12153A`, binafsha `#B49CFF`, pushti `#FF8FD0` (har sahnada bitta so'z), matn `#EEF0FF`. Shrift: Unbounded (sarlavha), Onest (UI). Sakrovchi easing yo'q; har sahnada sekin push-in.
Ovoz: har video ovozli (memory.md): `office/voice.py`, matni `voice.txt` (2-menejer yozadi); ovoz faqat o'zbekcha qismni aytadi, fransuzcha so'zlarni ovoz o'qimaydi. Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (past ovozda).
Format: «Give Me a Sign» o'yini (trend H.39 + A.1, izoh orqali interaktiv). **«Belgi» — faqat o'yin hazili, fol/folbinlik emas: hazil.**
Raqamlar (1/2/3) ekran so'zi hisobiga kiradi: shuning uchun hookda kartalar raqamsiz, raqamlar faqat 2- va 10-sahnada.

## Sahnalar

| # | s | Nima ko'rinadi | MOTION usuli | Ekrandagi so'z (≤4) | O'tish | Ovoz (media/sfx/...) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.4 | Qorong'i fon, 3 ta yopiq shisha karta yonib turadi (raqamsiz), tepada katta sarlavha niqobdan ochiladi, kursor kutadi | Niqobli va kinetik matn + Shisha pill va nur | Birini tanlang (2) | Sarlavha yuqoriga suriladi, kursor 2-kartaga | whoosh/simple-whoosh-382724.mp3 (0.0); pop/soft-pop-sfx-433612.mp3 (0.6) |
| 2 | 1.4–3.0 | Kartalar ustida 1, 2, 3 belgilari chiqadi; kursor 2-kartani bosadi (0.95 ga siqiladi), karta 3D aylana boshlaydi | Kursor bilan UI | 1 · 2 · 3 (3) | Karta aylanib, old tomoni ochiladi | click/mouse-click-290204.mp3 (2.2); click/flipcard-91468.mp3 (2.3) |
| 3 | 3.0–4.6 | 2-karta ochildi: «la pomme» (pushti chiziq), ostida «olma»; boshqa kartalar chuqurlikda 20° egilib suzadi | 3D perspektivadagi suzuvchi ekranlar | la pomme · olma (3) | Kamera 1-kartaga suriladi | pop/ui-pop-sound-316482.mp3 (3.4) |
| 4 | 4.6–6.2 | 1-karta aylanadi: «le café», ostida «qahva» | 3D perspektivadagi suzuvchi ekranlar | le café · qahva (3) | Karta chapga uriladi, 3-karta o'ngdan | click/flipcard-91468.mp3 (4.7); pop/pop-402324.mp3 (4.9) |
| 5 | 6.2–7.8 | 3-karta aylanadi: «le pain», ostida «non» | 3D perspektivadagi suzuvchi ekranlar | le pain · non (3) | Uchala karta kichrayib ustun bo'lib yig'iladi | click/flipcard-91468.mp3 (6.3); pop/pop-402324.mp3 (6.5) |
| 6 | 7.8–9.4 | Uch so'z ro'yxatda, faol nuqta biridan boshqasiga sakraydi; ro'yxat shisha sarlavha pilliga yig'iladi | Faol nuqtali ro'yxat + Shisha pill va nur | Aqlli takrorlash (2) | Pill «le café» kartasiga kengayadi | whoosh/swoosh-010-352856.mp3 (7.9); scifi/shine-6-268910.mp3 (8.6) |
| 7 | 9.4–11.4 | «le café» kartasi, ostida to'la kuch chizig'i; chiziq sekin kamayadi (bo'yoq binafsha → xira pushti) | Niqobli va kinetik matn | le café · Kuch susayadi (4) | Chiziq oxirida karta ostidan pill chiqadi | scifi/sci-fi-sfx-1-350830.mp3 (9.6, past) |
| 8 | 11.4–13.2 | Shisha «Takrorla» pill'i nur bilan yonadi; kursor kirib bosadi | Kursor bilan UI + Shisha pill va nur | Takrorla (1) | Bosish, chiziq to'lishga o'tadi | click/confirm-tap-394001.mp3 (12.2); pop/soft-subtle-ui-pop-sfx-348820.mp3 (12.3) |
| 9 | 13.2–14.8 | Kuch chizig'i qayta to'ladi, karta nur bilan yonadi | Niqobli va kinetik matn | Kuch qaytdi (2) | Karta Vivi shariga aylanadi (morf boshi) | success/success-340660.mp3 (13.3) |
| 10 | 14.8–16.6 | Vivi mushugi (faqat maskot) shisha pufak bilan, ichida savol | Shisha pill va nur + Logo morfi (boshi) | 1, 2, 3? (3) | Vivi shari Voilà! logosiga morf | notify/happy-message-ping-351298.mp3 (15.0) |
| 11 | 16.6–18.0 | Toza logo kartasi `public/icon.svg`, ostida qator va havola; oxirgi kadr fon rangida 1-kadrga ulanadi | Logo morfi | Izohga yozing (2) + voila-fr.up.railway.app (1) = 3 | — | scifi/benkirb-shine-1-268902.mp3 (16.7, past) |

Texnikalar: Kursor bilan UI, 3D perspektivadagi suzuvchi ekranlar, Shisha pill va nur, Niqobli va kinetik matn, Faol nuqtali ro'yxat, Logo morfi (MOTION.md, 6 xil).
SFX: hammasi `apps/Salut/media/sfx/` ro'yxatida topildi (Glob bilan); Bash bo'lmagani uchun `ls` o'rniga Glob ishlatildi.

## Manba va tekshiruv
- So'zlar `apps/Salut/src/data/course.ts` dan: le pain = non (263-qator), la pomme = olma (267), le café = qahva (283; alt: kofe). Boshqa so'z yo'q.
- «Aqlli takrorlash» — README 41-qator («so'z kuchi vaqt o'tishi bilan susayadi, Aqlli takrorlash»). Videoda faqat kuch chizig'i kamayishi va «Takrorla» orqali takrorlashga qaytish ko'rsatiladi; xotira kafolati, «unutmaysiz», narx va'dasi, «+XP» yoki boshqa raqam yo'q (hooks #5 rad etilgan). «Kuch qaytdi» — so'z kuchi chizig'i haqida, xotira haqida emas.
- Vivi faqat maskot (Super/«bepul» va'dasi yo'q). Narx yozilmaydi (49 000 / 69 000 ziddiyati). «1, 2, 3?» — o'yin chaqirig'i, ilova funksiyasi emas.
- Ekranda ≤4 so'z har sahnada (raqamlar hisobga olingan): eng ko'pi 7-sahnada 4 ta.
- Vaqt: sahnalar 1.4+1.6+1.6+1.6+1.6+1.6+2.0+1.8+1.6+1.8+1.4 = 18.0 s; har biri 1.2–2.5 s, oxirgi logo 1.4 s.

Tahrir: (1) «senga/tanlading» → «sizga/tanladingiz» — ekrandagi «tanlang/yozing» bilan bir xil murojaat; caption'dan va'da («so'zingni birga ko'ramiz») va «Voilà!da» olib tashlandi, matn qisqartirildi. (2) 10-sahna matni «1, 2 yoki 3?» → «1, 2, 3?» (4→3 so'z). (3) Vaqt (18.0 s), xeshteg (5), narx yo'qligi, faktlar (course.ts: le pain/la pomme/le café; README 41) tekshirildi, MOTION usullari 6 xil — o'zgarishsiz.
- Noaniq joy: apps/Salut/CLAUDE.md «so'ra» deydi, ofis qoidasi so'ramaslikni buyuradi — xavfsiz variant tanlandi (hook raqamsiz, raqamlar 2/10-sahnada).
