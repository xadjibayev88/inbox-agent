# 20261223-s1310-gotopic-1 — «Rejam vs haqiqat»: Kunlik vazifalar (20 s, 9:16, 30 fps)
Manba: hooks.md tanlovi #2, trends A.2 (Vision Board vs. Reality) + C.10 (izohga raqam), prompts U17 (screencast-birinchi), ref-4 (bo'lim paneli). Ranglar/shrift: MOTION.md (fon #0B0D24, binafsha #B49CFF, pushti #FF8FD0 faqat bitta urg'u so'z, oltin #FFD23F faqat mukofot; Hangul — Noto Sans KR). Harflar qimirlamaydi (plita faqat kirib-chiqadi/siljiydi). Qo'shiq audiosi YO'Q. Fon: apps/gotopic/media/sfx/music/nightfall-future-bass-music-228100.mp3 (past ovoz). Narx YO'Q.

## Tanlangan kombinatsiya (aynan kodden)
`QUEST_POOL` (apps/gotopic/src/engine/game.ts:578-585) + `dailyQuests()` (birinchisi doim «ball», qolgan 2 ta tasodifiy) + Quests.tsx («Kunlik vazifalar» sarlavhasi, «Uchalasini bajarsangiz — +30 Hori»):
1. «20 ball to'plang» (xp, goals 20/30/40 dan 20)
2. «1 ta dars tugating» (lessons, goals 1/2/3 dan 1)
3. «1 marta mashq qiling» (practice, goals 1/2 dan 1)
Bu kombinatsiya kodda mumkin (xp + lessons + practice). Ekranga ilova ekran-yozuvi (screencast) yoziladi; kombinatsiya montaj uchun tanlangan, «bugungi» haqiqiy vazifa deb da'vo qilinmaydi.

QAROR (≤4 so'z qoidasi): job g'oyasidagi «Hori bilan {n} ta xabar almashing» 6 so'z — bir kadrga sig'maydi va qisqartirib bo'lmaydi (aynan matn kerak). Shuning uchun uning o'rniga «1 marta mashq qiling» (4 so'z). Hori faqat mukofotda: «+30 Hori» (Quests.tsx QUESTS_BONUS = 30).

Ekran so'zi hisobi: UI kartasidagi matn hisobga kiradi. Shu sabab kartaning boshqa qatorlari har sahnada xira (blur, o'qilmaydi), o'qiladigan qator = 1 blok. Qator tik belgilangach chiqib ketadi, o'rniga Hangul plita keladi (bir kadrda ikkalasi emas).

| # | Vaqt (s) | Ko'rinadi | MOTION.md usuli | Ekran so'zi | O'tish | Ovoz (apps/gotopic/media/sfx/) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.3 | ILMOQ. Qorong'i fon, «Kunlik vazifalar» kartasi: 3 ta belgilanmagan qator (matn xira), kursor birinchi qatorga yaqinlashadi | 1 Kursor bilan UI + 5 Niqobli matn | «Nechta vazifa BAJARASIZ?» (3; BAJARASIZ pushti) | niqob yopiladi | whoosh/quick-double-swish-sfx-230502.mp3 |
| 2 | 1.3–3.0 | REJAM: shisha plitada xira yozuv, plita o'chadi | 6 Shisha pill va nur | «Rejam» + «kuniga 3 soat» (4; xira, faqat rejam tomonida) | plita pastga siljib o'chadi | pop/soft-pop-sfx-433612.mp3 |
| 3 | 3.0–4.4 | HAQIQAT: haqiqiy Kunlik vazifalar kartasi (Quests.tsx) 3D egiladi, 18° suzadi | 2 3D suzuvchi ekran | «Haqiqat» + «Kunlik vazifalar» (3) | kamera karta orasidan o'tadi | whoosh/whoosh-end-384629.mp3 |
| 4 | 4.4–6.7 | 1-qator: kursor bosadi, «20 ball to'plang» belgilanadi (0.9 s); qator chiqib ketadi, plita 점수 ochiladi (1.4 s) | 4 Faol nuqtali ro'yxat + 1 Kursor | avval «20 ball to'plang» (3), keyin 점수 (1) | nuqta pastga sakraydi | click/confirm-tap-394001.mp3, pop/ui-pop-sound-316482.mp3 |
| 5 | 6.7–9.0 | 2-qator: «1 ta dars tugating» belgilanadi; plita 수업 | 4 Faol nuqtali ro'yxat + 1 Kursor | «1 ta dars tugating» (4), keyin 수업 (1) | nuqta sakraydi | click/confirm-tap-394001.mp3, pop/ui-pop-sound-316482.mp3 |
| 6 | 9.0–11.3 | 3-qator: «1 marta mashq qiling» belgilanadi; plita 연습 | 4 Faol nuqtali ro'yxat + 1 Kursor | «1 marta mashq qiling» (4), keyin 연습 (1) | nuqta bonus tugmaga o'tadi | click/confirm-tap-394001.mp3, pop/ui-pop-sound-316482.mp3 |
| 7 | 11.3–13.2 | Bonus tugma yonadi, oltin mukofot | 6 Shisha pill va nur | «Hammasi bajarildi» + «+30 Hori» (4; ilova matnining qismi) | pill kengayib savolga aylanadi | success/success-340660.mp3 |
| 8 | 13.2–15.0 | Katta savol niqob ortidan chiqadi | 5 Niqobli va kinetik matn | «Bugun nechta vazifa bajardingiz?» (4) | niqob yopiladi | whoosh/simple-whoosh-02-433006.mp3 |
| 9 | 15.0–16.6 | Uch shisha doira, ichida raqam | 6 Shisha pill va nur | «1, 2 yoki 3?» (4) | doiralar yig'iladi | pop/pop-402324.mp3 |
| 10 | 16.6–18.5 | Izoh pufagi + xatcho'p ikonkasi | 6 Shisha pill va nur | «Izohga yozing, saqlab qo'ying» (4) | pill logoga kichrayadi | pop/soft-pop-sfx-433612.mp3 |
| 11 | 18.5–20.0 | Pill Go Topic logosiga (public/icon.svg) morf, havola; oxirgi kadr 1-kadrga ulanadi | 8 Logo morfi | «Go Topic» + gotopic.up.railway.app | — | success/sfx-acceptation-363730.mp3 |

Bo'lim paneli (usul 7): sahnalar 2–11 tepasida 3 nuqtali matnsiz progress (Rejam / Haqiqat / Savol) — so'z hisobiga kirmaydi.
Usullar: 1, 2, 4, 5, 6, 7, 8 (≥3 ✔). Ilmoq 0–1.3 s; har sahna 1.3–2.3 s; logo 1.5 s; jami 20 s.

Tahrir: (1) logo 1.6 s → 1.5 s (MOTION.md ≤1.5), 10-sahna 16.6–18.5 s ga cho'zildi, jami 20.0 s; (2) tavsifda «ball, dars, mashq» — «masalan» bilan (vazifalarning 2 tasi tasodifiy); #koreytili dublikat olib tashlandi; (3) sarlavha ixchamlandi. Faktlar (Quests.tsx matnlari, +30 Hori) kodda tasdiqlandi; narx yo'q; Hangul «o'zimiz yozdik, nashrdan oldin tekshirilsin» belgisi saqlandi.

## Koreys so'zlari (grep natijasi)
- 점수 — apps/gotopic/content/dictionary/korean-dictionary-source.jsonl:22349 («score; grade»). Ko'rsatma «ball». course.ts da yo'q. Tarjima/o'qilish (jeomsu) — o'zimiz yozdik.
- 수업 — jsonl:15087 («a class»). Ko'rsatma «dars». course.ts da yo'q. O'qilish (sueop) — o'zimiz yozdik.
- 연습 — jsonl:18251; course.ts da 3 marta uchraydi. «mashq». O'qilish (yeonseup) — o'zimiz yozdik.
- Lug'atda romanizatsiya bo'sh, tarjima inglizcha: o'zbekcha ma'no va o'qilishi o'zimiz yozdik, nashrdan oldin tekshirilsin.

## Faktlar va cheklar
- «kuniga 3 soat» FAQAT 2-sahnada «rejam» tomonida, ilova da'vosi emas. 3-sahnadan keyin hech qaerda.
- Ilovada faqat: Kunlik vazifalar kartasi, 3 ta vazifa, mukofot Hori (+30 bonus). «Yarim tunda yangilanadi» matni ekranga qo'yilmaydi.
- Yo'q: narx, Super obuna, natija va'dasi («3 soatda ...»), qo'shiq, to'qima raqam.
- Vazifa maqsadlari (20/1/1) kunga qarab o'zgaradi — tavsifda «maqsad kunga qarab o'zgaradi» deb yozilmaydi, faqat «vazifalar har kuni yangi».
