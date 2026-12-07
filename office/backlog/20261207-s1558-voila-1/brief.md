# Brief — 20261207-s1558-voila-1 (Voilà!, «Tug'ilgan oying qaysi?»)

Uzunlik: 18.0 s, 9:16, 30 fps. Hook: tanlangan #1 «Tug'ilgan oying qaysi?» (hooks.md, jami 19). Fon `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0` (har sahnada bitta so'z), matn `#EEF0FF`. Shrift: Unbounded (sarlavha), Onest (UI).
Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (past ovozda; kesishlar zarbga).

## Sahnalar

| # | s | Nima ko'rinadi | MOTION usuli | Ekrandagi so'z (≤4) | O'tish | Ovoz (media/sfx/...) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.4 | Qorong'i fon, katta Unbounded savol, «oying» ostida pushti chiziq niqobdan ochiladi | Niqobli va kinetik matn | Tug'ilgan oying qaysi? (3) | Savol harflarga bo'linib 12 ta kafelga aylanadi (morf) | whoosh/whoosh-velocity-383019.mp3 (0.0); pop/soft-pop-sfx-433612.mp3 (0.5) |
| 2 | 1.4–3.2 | 12 oy to'ri (3x4) shisha kafel, kafelda faqat kursdagi emoji; kursor kirib mars kafeli ustiga keladi | Kursor bilan UI + Shisha pill | Oyingni tanla (2) | Kursor bosadi, kafel 0.95 ga siqiladi va kartaga o'sadi | pop/ui-pop-sound-316482.mp3 (1.5); click/mouse-click-290204.mp3 (3.0) |
| 3 | 3.2–5.0 | Shisha karta: katta pushti «mars», ostida «mart», yonida kursdagi emoji | Shisha pill va nur (ichida binafsha-pushti shar) | mars · mart (2) | Karta yuqoriga siljiydi, ostidan gap chiqadi | success/success-340660.mp3 (3.3) |
| 4 | 5.0–6.8 | Karta ostida kurs gapi harf-harf yoziladi, «mars» pushti | Niqobli va kinetik matn | Mars apporte les fleurs. (4) | So'zlar chiziq ortiga kirib ketadi | typing/keyboard-typing-fast-371229.mp3 (5.0, 1 s) |
| 5 | 6.8–8.4 | Shu gapning o'zbekcha tarjimasi niqobdan chiqadi, «Mart» pushti | Niqobli va kinetik matn | Mart gullarni olib keladi. (4) | Kamera orqaga: karta to'rga qaytib kichrayadi (morf) | whoosh/simple-whoosh-382724.mp3 (8.1) |
| 6 | 8.4–9.8 | To'r, kursor avgust kafelini bosadi, karta: «août» / «avgust» | Kursor bilan UI + Shisha pill | août · avgust (2) | Urilish: karta chapga, keyingi o'ngdan kiradi | click/confirm-tap-394001.mp3 (8.9); pop/pop-402324.mp3 (9.0) |
| 7 | 9.8–11.2 | Karta: «janvier» / «yanvar» | Shisha pill va nur | janvier · yanvar (2) | Urilish, keyingisi pastdan | pop/soft-ui-pop-light-minimal-click-451232.mp3 (9.9) |
| 8 | 11.2–12.6 | Karta: «décembre» / «dekabr» | Shisha pill va nur | décembre · dekabr (2) | Karta yig'ilib 4 qatorli ro'yxatga bo'linadi | pop/pop-402324.mp3 (11.3); whoosh/swoosh-014-383768.mp3 (12.4) |
| 9 | 12.6–14.4 | To'rt qator ustma-ust: mars, août, janvier, décembre; faol nuqta biridan boshqasiga sakraydi, faol so'z to'q, qolgani xira | Faol nuqtali ro'yxat | mars août janvier décembre (4) | Ro'yxat izoh pufagiga (shisha pill) yig'iladi | click/ui-sound-270349.mp3 (zarbda, 3 marta) |
| 10 | 14.4–16.5 | Shisha izoh pufagi ichida yozuv; Vivi mushugi pufak yonida paydo bo'ladi (faqat maskot, ovozsiz) | Shisha pill va nur + Logo morfi (boshlanishi) | Izohda oyingni yoz (4) | Vivi shari Voilà! logosiga morf | notify/happy-message-ping-351298.mp3 (14.6); scifi/shine-6-268910.mp3 (16.2) |
| 11 | 16.5–18.0 | Toza logo kartasi `public/icon.svg`, ostida bitta qator va havola; oxirgi kadr 1-kadr fon rangiga ulanadi | Logo morfi | Fransuzcha, o'yin kabi (3) + havola voila-fr.up.railway.app (1) = 4 | — | scifi/benkirb-shine-1-268902.mp3 (16.6, past) |

Texnikalar: Kursor bilan UI, Faol nuqtali ro'yxat, Niqobli va kinetik matn, Shisha pill va nur, Logo morfi (5 xil). Sakrovchi easing yo'q; har sahnada sekin push-in.

## Manba qatorlari (apps/Salut/src/data/course-ext.ts, dars u19l1 «Oylar va vaqt» va u19l2 «Kuz va qish oylari»)

| Ekranda | Kursdagi yozuv | Qator |
|---|---|---|
| mars / mart | `"fr": "le mars"`, `"uz": "mart"` | 5722-5723 |
| mars sahnasi emoji | kursdagi `emoji` maydoni (mars) | 5724 |
| Mars apporte les fleurs. / Mart gullarni olib keladi. | sentences, `fr` va `uz` aynan | 5779-5780 |
| août / avgust | `"fr": "l'août"`, `"uz": "avgust"` | 5762-5763 |
| janvier / yanvar | `"fr": "le janvier"`, `"uz": "yanvar"` | 5706-5707 |
| décembre / dekabr | `"fr": "le décembre"`, `"uz": "dekabr"` | 5844-5845 |
| To'rdagi 12 kafel emojisi | har oyning `emoji` maydoni: janvier 5708, février 5716, mars 5724, avril 5732, mai 5740, juin 5748, juillet 5756, août 5764, septembre 5822, octobre 5830, novembre 5838, décembre 5846 | shu qatorlar |

Belgilash:
- Artikl: kursda «le janvier», «l'août», «le mars», «le décembre»; videoda ixchamlik uchun artiklsiz (janvier, mars, août, décembre) yoziladi. Bu ixchamlashtirish, kursdan boshqa so'z qo'shilmagan.
- O'yin/hazil: «oyni tanla → shu oyning fransuzcha nomi» o'yin formati. Oyga «mos» so'z, shaxsiyat yoki taqdir bog'lanmagan; mars gapi — kursdagi shu oyga oid jumla, funksiya va'dasi emas. Tanlangan oy (mars) ixtiyoriy namuna.
- Ilovada «tug'ilgan oyni tanlash» funksiyasi yo'q; ilova ichida bu sahnalar kurs dars kartalari uslubida ko'rsatiladi, ilova interfeysi deb da'vo qilinmaydi.
- O'qilishi (transkripsiya) ekranga qo'yilmagan: kursdan olingan o'qilish ma'lumoti topilmadi, o'zing yozma.
- Vivi: faqat maskot sifatida (sahna 10); Vivi ovozli suhbat yoki «Vivi aytadi» va'dasi yo'q; Super belgisi va «bepul» so'zi yo'q. Narx yo'q.
- Raqamlar ekranda yo'q (12 oy to'ri faqat vizual).

## Ijro eslatmalari
- Birinchi 1 s: sahna 1 savoli to'liq o'qiladi; 0.8 s dan to'r pastdan suzib kirishni boshlaydi (sahna 2 ga morf).
- Bir holatda 0.5 s dan ortiq qotish yo'q (push-in/suzish bor). Kirish 0.35–0.6 s, chiqish 0.25–0.4 s.
- Tekshiruv: har sahnada so'z soni ≤4; fransuzcha so'zlar pushti chiziq/urg'u rangida; yakuniy kadr toza.

Tahrir: (1) sahna 11 ekran matni «Voilà! Fransuzcha, o'yin kabi» 4 so'z + havola = 5 edi, «Fransuzcha, o'yin kabi» + havola = 4 ga qisqartirildi; (2) sahna 8 dan tekshirib bo'lmaydigan «hozirgi oy» olib tashlandi, mars emoji qatori 5724 ga to'g'rilandi; (3) caption 2-qatori «Oyingizni tanlang» (ilovada bunday funksiya yo'q) o'rniga kursdagi oylar ro'yxatiga almashtirildi.
