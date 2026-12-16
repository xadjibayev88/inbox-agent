# Brief — 20261208-s1748-gotopic-2 (Go Topic, «눈치 — bu nima?»)

Uzunlik: 20.0 s, 9:16, 30 fps. Hook: tanlangan #1 (hooks.md, 19). Palitra: tungi `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0`, oltin `#FFD23F` faqat javob galochkasida; matn `#EEF0FF`. Shriftlar: Unbounded / Onest / Noto Sans KR (Hangul).
Ovoz: «Qo'qonlik smmchi Yusufxon» (`office/voice.py`, matn `voice.txt`, 2-menejer); koreyscha so'zlarni ovoz o'qimaydi, faqat o'zbekcha ma'no. Musiqa: `media/sfx/music/` dan yengil beat (past), kesishlar zarbda. Harflar qimirlamaydi; faqat niqob bilan kirish/chiqish.
Format: viktorina «ma'nosini topasizmi» (bugungi «hafta kuni», kechagi «oy/ism» interaktivlaridan boshqa: tanlash emas, 3-2-1 taxmin). Funksiya: lug'at qidiruvi. K-drama yo'nalishi (70% qoidasi).

## Sahnalar

| # | s | Nima ko'rinadi | MOTION usuli | Ekrandagi so'z (≤4) | O'tish | Ovoz (media/sfx/...) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.6 | Qorong'i fon, katta Hangul «눈치» niqobdan ochiladi, ostida savol | Niqobli va kinetik matn | 눈치 — bu nima? (3) | Hangul yuqoriga siljiydi, qidiruv shisha pill'i pastdan chiqadi | whoosh/whoosh-velocity-383019.mp3 (0.0); pop/soft-pop-sfx-433612.mp3 (0.6) |
| 2 | 1.6–3.4 | Lug'at ekrani: shisha qidiruv pill'i, kursor kirib «눈치» yozadi | Kursor bilan UI + Shisha pill va nur | 눈치 (1) | Enter bosiladi, pill siqiladi | typing/keyboard-typing-fast-371229.mp3 (1.8, 1 s); click/mouse-click-290204.mp3 (3.1) |
| 3 | 3.4–4.8 | 3-2-1 hisoblagich pill ichida, raqamlar almashadi (har biri 0.4 s) | Niqobli va kinetik matn | 3 · 2 · 1 (1) | Raqam yorug'lik bilan ma'no kartasiga ochiladi | pop/ui-pop-sound-316482.mp3 (3.5, 3.9, 4.3) |
| 4 | 4.8–6.6 | Shisha ma'no kartasi: «눈치», ostida «vaziyatni sezish qobiliyati» (o'zbekcha, manba pastda), oltin galochka | Shisha pill va nur | vaziyatni sezish (2) | Karta chapga uriladi, 2-so'z o'ngdan | success/success-340660.mp3 (4.9); whoosh/simple-whoosh-382724.mp3 (6.4) |
| 5 | 6.6–8.2 | Katta «아이고» ... qidiruvga yoziladi, 3-2-1 | Kursor bilan UI + Niqobli matn | 아이고 (1) | Hisoblagich → karta | typing/keyboard-typing-fast-371229.mp3 (6.8); pop/pop-402324.mp3 (7.4, 7.7) |
| 6 | 8.2–9.6 | Karta: «아이고» — «voy! (hayrat, og'riq undovi)» | Shisha pill va nur | voy! hayrat (2) | Urilish, keyingisi pastdan | success/success-340660.mp3 (8.3) |
| 7 | 9.6–11.2 | «오빠» yoziladi, 3-2-1 | Kursor bilan UI | 오빠 (1) | Hisoblagich → karta | click/confirm-tap-394001.mp3 (9.8); pop/pop-402324.mp3 (10.4, 10.7) |
| 8 | 11.2–12.8 | Karta: «오빠» — «qiz bolaning akasi/yoshi kattaroq yigit» | Shisha pill va nur | qizning akasi (2) | Urilish | success/success-340660.mp3 (11.3) |
| 9 | 12.8–14.6 | «진짜» yoziladi, 3-2-1, karta: «haqiqatan, rostdan» | Kursor bilan UI + Shisha pill | 진짜 · rostdan (2) | 4 karta kichrayib 4 qatorli ro'yxatga yig'iladi (morf) | click/ui-sound-270349.mp3 (13.0); success/success-340660.mp3 (14.0); whoosh/swoosh-014-383768.mp3 (14.4) |
| 10 | 14.6–16.8 | Ro'yxat: 눈치 / 아이고 / 오빠 / 진짜; faol nuqta zarbda sakraydi, faol qator to'q, qolgani xira | Faol nuqtali ro'yxat | Nechtasini bilardingiz? (3) | Ro'yxat izoh pufagiga yig'iladi | click/ui-sound-270349.mp3 (15.0, 15.6, 16.2) |
| 11 | 16.8–18.4 | Shisha pufak, yoziladigan satr; Hori yo'lbars maskot yonida; pufak logo shariga morf | Shisha pill va nur | Izohga yozing (2) | Shar logoga morf | notify/happy-message-ping-351298.mp3 (16.9); scifi/shine-6-268910.mp3 (18.1) |
| 12 | 18.4–20.0 | Toza logo kartasi `public/icon.svg`, ostida «Hangul — TOPIK 6» va havola | Logo morfi | gotopic.up.railway.app (1) + Hori yo'lbars | — | scifi/benkirb-shine-1-268902.mp3 (18.5, past) |

Texnikalar: Kursor bilan UI, Niqobli va kinetik matn, Shisha pill va nur, Faol nuqtali ro'yxat, Logo morfi (5 xil, MOTION.md). Sakrovchi easing yo'q.

## Manba va tekshiruv
- Hangul so'zlar `apps/gotopic/content/dictionary/korean-dictionary-source.jsonl` (Wiktionary, CC BY-SA) da bor: 눈치 «ability to sense what is right/wrong in a situation; state of mind inferred from facial expressions», 아이고 «expression of surprise; oh, ouch», 오빠 «elder brother of a female; somewhat older male», 진짜 «really; actually; real». O'zbekcha qisqa izohlar shu inglizcha izohdan tarjima qilingan. `dictionary-uz.jsonl` dagi rasmiy o'zbekcha izohlar bilan solishtirish ishlab chiqaruvchi (2-menejer) bosqichida: farq bo'lsa, ilova izohi ustun.
- Romanizatsiya ekranga yozilmaydi (lug'atda bo'sh). «Tarjima qilib bo'lmaydi» demaymiz.
- Funksiya: README «Lug'at — 30 000 so'z; Hangul, o'zbekcha, inglizcha bo'yicha qidiruv». Videodagi qidiruv ekrani ilovadagi lug'at ko'rinishiga mos qilib quriladi (ui-ux-pro-max tekshiruvi).
- Drama kadri, aktyor va qo'shiq audiosi yo'q. Hori faqat maskot (Super va'dasi yo'q). Hamma sahnada ≤4 so'z.
