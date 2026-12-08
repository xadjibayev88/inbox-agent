# Brief — 20261208-s1756-gotopic-2 (Go Topic, mini-test «3 savol — nechtasini topasiz?»)

Uzunlik: 20.0 s, 9:16, 30 fps. Hook: tanlangan #1 «3 savol: nechtasini topasiz?» (hooks.md, 19 ball). Palitra: tungi `#0B0D24`, kartalar `#12153A`, binafsha `#B49CFF`, pushti `#FF8FD0`, oltin `#FFD23F` faqat to'g'ri javob galochkasida; matn `#EEF0FF`. Shriftlar: Unbounded (o'zbekcha) / Onest / Noto Sans KR (Hangul).
Ovoz: diktor yo'q (ovozsiz tushunilsin). Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (past), kesishlar zarbda. Harflar qimirlamaydi; faqat niqob bilan kirish/chiqish.
Format: mini-test, izohga javob (trends A.35). Funksiya: «TOPIK uslubidagi mashqlar: grammatika savollari izoh bilan». Hech qayerda «rasmiy TOPIK» deyilmaydi, faqat «TOPIK uslubidagi». Narx yo'q. Hori faqat maskot (Super va'dasi yo'q).

## Ekran so'zlarini sanash qoidasi (≤4, har sahnada tekshiriladi)
- Har o'zbekcha so'z = 1.
- Hangul gap (bo'sh joyli yoki to'ldirilgan) = 1 birlik (bitta grafik blok, so'z emas).
- Variant chiplar qatori (4 ta Hangul chip) = 1 birlik (bitta blok).
- Sanagich/progress paneli (1/3, 2/3, 3/3 yoki 3-2-1 raqami) = 1 birlik. 3-2-1 raqami sanagich o'rnida almashadi, ustiga qo'shilmaydi.
- Hori maskoti va logo so'z emas; havola = 1.
- Natija: savol sahnasi = gap + chiplar + sanagich = 3; javob sahnasi = to'ldirilgan gap + izoh (2 so'z) + sanagich = 4. Hangul'ni alohida token deb sanasak (3 token + 4 chip) 4 dan oshadi, shuning uchun yuqoridagi blok qoidasi qabul qilingan (hisobotda aytiladi).

## Savollar — topik.ts GRAMMAR dan aynan (variantlar tartibi faylda tekshirildi)
| # | Gap (`q`) | To'g'ri (`a`) | Variantlar (`options`, fayldagi tartib) | Izoh (`why`, fayldan) |
|---|---|---|---|---|
| 1 | 선생님___ 한국 사람이에요. | 은 | 은 / 는 / 를 / 에서 | «선생님» undosh bilan tugaydi, shuning uchun «은». |
| 2 | 친구___ 와요. | 가 | 가 / 이 / 을 / 에서 | Ega qo'shimchasi: unlidan keyin «가», undoshdan keyin «이». |
| 3 | 저는 커피___ 좋아해요. | 를 | 를 / 을 / 은 / 에서 | «커피» unli bilan tugaydi, shuning uchun «를». |
Fayldagi tartibda to'g'ri javob doim birinchi: videoda spoyler bo'lmasligi uchun chiplar joyi aralashtiriladi (to'plam o'zgarmaydi): 1-savol 는 · 를 · 은 · 에서; 2-savol 이 · 가 · 을 · 에서; 3-savol 을 · 은 · 에서 · 를. Ilovaning o'zida aralashtirish bor-yo'qligi tekshirilmagan; shu sababli videoga «ilovada shu tartibda» deb va'da yozilmaydi.
Ekrandagi qisqa izoh (fayl izohining qisqartmasi, ma'no o'zgarmaydi): 1 «undosh → 은», 2 «unli → 가», 3 «unli → 를».

## Sahnalar

| # | s | Nima ko'rinadi | MOTION usuli | Ekrandagi so'z (≤4) | O'tish | Ovoz (media/sfx/...) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.6 | Qorong'i fon, katta «3» niqob ortidan chiqadi, ostida savol harflari niqobdan ochiladi; kursor «3» ni bosadi | Niqobli va kinetik matn + Kursor bilan UI | 3 savol: nechtasini topasiz? (4) | «3» kichrayib yuqori progress panelining 1-segmentiga uchadi, gap pastdan chiqadi | whoosh/whoosh-velocity-383019.mp3 (0.0); click/mouse-click-290204.mp3 (0.9) |
| 2 | 1.6–3.9 | 1-savol: `선생님 ___ 한국 사람이에요.` bo'sh joy pushti nur bilan miltillaydi; ostida 4 chip (는 · 를 · 은 · 에서); kursor chiplar ustida suzadi; pill ichida 3-2-1 (har biri 0.4 s, 2.6 s dan) | Kursor bilan UI + Shisha pill va nur + Bo'lim paneli | gap + chiplar + 1/3→3·2·1 (3 birlik) | 1 da kursor to'g'ri chip ustida to'xtaydi, boshqa chiplar xiralashadi | pop/soft-pop-sfx-433612.mp3 (1.7); pop/ui-pop-sound-316482.mp3 (2.6, 3.0, 3.4) |
| 3 | 3.9–5.9 | To'g'ri chip «은» oltin yonadi, bo'sh joyga uchib kirib gap to'ladi; galochka; ostida izoh | Shisha pill va nur + Niqobli matn | undosh → 은 (2) + gap (1) + 1/3 (1) = 4 | Gap yuqoriga niqob bilan chiqib ketadi, panel 2/3 ga o'tadi | click/mouse-click-290204.mp3 (3.9); success/success-340660.mp3 (4.0); whoosh/simple-whoosh-382724.mp3 (5.7) |
| 4 | 5.9–8.2 | 2-savol: `친구 ___ 와요.` chiplar 이 · 가 · 을 · 에서; kursor suzadi; 3-2-1 (6.9 s dan) | Kursor bilan UI + Shisha pill va nur | gap + chiplar + 2/3→3·2·1 (3) | 1 da kursor «가» ustida to'xtaydi | pop/soft-pop-sfx-433612.mp3 (6.0); pop/ui-pop-sound-316482.mp3 (6.9, 7.3, 7.7) |
| 5 | 8.2–10.2 | «가» oltin, gap to'ladi, galochka | Shisha pill va nur + Niqobli matn | unli → 가 (2) + gap (1) + 2/3 (1) = 4 | Niqob bilan yuqoriga, panel 3/3 ga | click/mouse-click-290204.mp3 (8.2); success/success-340660.mp3 (8.3); whoosh/simple-whoosh-382724.mp3 (10.0) |
| 6 | 10.2–12.5 | 3-savol: `저는 커피 ___ 좋아해요.` chiplar 을 · 은 · 에서 · 를; kursor; 3-2-1 (11.2 s dan) | Kursor bilan UI + Shisha pill va nur | gap + chiplar + 3/3→3·2·1 (3) | 1 da kursor «를» ustida to'xtaydi | pop/soft-pop-sfx-433612.mp3 (10.3); pop/ui-pop-sound-316482.mp3 (11.2, 11.6, 12.0) |
| 7 | 12.5–14.5 | «를» oltin, gap to'ladi, galochka; panelning 3 segmenti ham to'ladi | Shisha pill va nur + Niqobli matn | unli → 를 (2) + gap (1) + 3/3 (1) = 4 | 3 segment halqa bo'lib yig'iladi | click/mouse-click-290204.mp3 (12.5); success/success-340660.mp3 (12.6); whoosh/swoosh-014-383768.mp3 (14.3) |
| 8 | 14.5–16.5 | Markazda «3» nuqta (3 shisha shar) sarlavha atrofida aylanib yig'iladi; savol sarlavhasi niqobdan | Sarlavha atrofidagi halqa + Niqobli matn | Nechta topdingiz? (2) + 3 nuqta (1) = 3 | Sharlar izoh pufagiga morf | pop/pop-402324.mp3 (14.8, 15.1, 15.4); notify/happy-message-ping-351298.mp3 (16.0) |
| 9 | 16.5–18.5 | Shisha pufak, yoziladigan satr; Hori yo'lbars maskot yonida kursor yozadi; pufak logo shariga morf | Shisha pill va nur + Kursor bilan UI | Izohga yozing (2) | Shar logoga morf | typing/keyboard-typing-fast-371229.mp3 (16.6, 1 s); scifi/shine-6-268910.mp3 (18.2) |
| 10 | 18.5–20.0 | Toza logo kartasi `public/icon.svg`, Hori yo'lbars yonida, bitta qator va havola | Logo morfi | TOPIK uslubidagi mashqlar (3) + gotopic.up.railway.app (1) = 4 | — | scifi/benkirb-shine-1-268902.mp3 (18.5, past) |

Texnikalar (MOTION.md): Kursor bilan UI, Niqobli va kinetik matn, Shisha pill va nur, Bo'lim paneli, Sarlavha atrofidagi halqa, Logo morfi (6 xil, kamida 3). Sakrovchi easing yo'q, crossfade yo'q. Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3`, past, sahna kesishlari zarbda.
Havola (oxirgi kadr): https://gotopic.up.railway.app

## Manba va tekshiruv
- Savollar, variantlar, to'g'ri javoblar va izohlar: `apps/gotopic/src/data/topik.ts` GRAMMAR (savollar 선생님___, 친구___, 저는 커피___ aynan shu faylda; options tartibi yuqoridagi jadvalda). Hangul gap va chiplar boshqa joydan olinmagan.
- Funksiya: brand.md «TOPIK mashqlari»; job.json «TOPIK uslubidagi mashqlar: grammatika savollari izoh bilan (96 savol)». «96 savol» ekranga yozilmaydi (videoda isbotlanmaydi).
- Barcha SFX fayllari `apps/gotopic/media/sfx/` da mavjudligi Glob bilan tekshirilgan.
- Raqam yo'q (narx ham yo'q), «hamma topa olmaydi» kabi da'vo yo'q. Aynan 3 savol, sanagich 1/3, 2/3, 3/3 bilan isbotlanadi.
- `INSTAGRAM.md` repoda topilmadi; tavsif brand.md va script-brain qoidalari bo'yicha yozildi.
- Tahrir: (1) 3-savol izohi topik.ts dagi aynan «커피» izohiga to'g'rilandi (avval boshqa savolning izohi turgan edi). (2) Izohdan «kelishik» atamasi va ortiqcha qatorlar olib tashlandi (ixcham). (3) Vaqt yig'indisi 20.0 s, ekran so'zlari ≤4, ≥3 usul, xeshteg 5, narx va «rasmiy TOPIK» yo'qligi tekshirildi, o'zgarishsiz.
