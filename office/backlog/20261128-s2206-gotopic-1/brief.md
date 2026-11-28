# Brief — 20261128-s2206-gotopic-1 (Go Topic, karaoke-o'qish)

Format: 9:16, 15 s, ref-14 uslubi: bitta funksiya (Hangul gapni bo'g'inma-bo'g'in o'qish), bitta va'da (gapni o'qiy olasiz), kuchli ovoz. Narx va "bepul" videoda yo'q.
Palitra: faqat ilova (tungi): fon `#0B0D24`, kartalar `#12153A`, binafsha `#B49CFF`, pushti `#FF8FD0` (yonayotgan bo'g'in), oltin `#FFD23F` (faqat XP), matn `#EEF0FF`.
Shriftlar: Hangul — Noto Sans KR 900; sarlavha — Unbounded 800; romanizatsiya/tarjima — Onest 600.
Ilmoq: «Bu gapni o'qiy olasizmi?» (hooks.md, tanlangan 2-variant), 2-beat «Birga o'qing».
Takrorlanmaydi: TOPIK ustunlari, 30 000 so'z hisoblagichi, Hangul halqasi (mavjud gotopic-1 g'oyasi).

## Gap manbasi (to'qima emas)
Fayl: `apps/gotopic/scripts/korean-course-data.py`, `SENTENCES["Salomlashish"]`, 2-gap (37-qator):
- Koreyscha: **만나서 반갑습니다.**
- Romanizatsiya: **mannaseo bangapseumnida.**
- O'zbekcha: **Tanishganimdan xursandman.**
Ikkinchi manba (bir xil gap bor): `apps/gotopic/legacy/public/catalog.json` (grep bilan tasdiqlandi).
Tekshiruv: Koreya rasmiy romanizatsiyasi (RR) bo'yicha 만나서 = man-na-seo, 반갑습니다 = ban-gap-seum-ni-da; fayldagi yozuv bilan mos. Ma'nosi «Tanishganimdan xursandman» — to'g'ri. Bo'g'inlar: 만 man · 나 na · 서 seo · 반 ban · 갑 gap · 습 seum · 니 ni · 다 da (8 bo'g'in). Bo'g'in ostidagi yozuv shu RR bo'linishidan; ma'nolari alohida bo'g'inga berilmaydi.
Ro'yxat sahnasi (6-sahna) uchun shu bo'limdagi boshqa haqiqiy gaplar: 감사합니다, 선생님. (gamsahamnida, seonsaengnim. — Rahmat, ustoz.) · 안녕히 가세요! (annyeonghi gaseyo! — Xayr! ketayotgan kishiga) · 네, 괜찮아요. (ne, gwaenchanayo. — Ha, hechqisi yo'q.). Ro'yxatda faqat Hangul + romanizatsiya ko'rsatiladi (kadrda joy tor); bo'lim nomi «Salomlashish» (shu fayldan).
Haqiqiy raqamlar (README.md): 88 dars, 264 gap. Boshqa raqam yo'q. Hori — maskot (brand.md).

## Sahnalar

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'zlar | O'tish | Ovoz (apps/gotopic/media/sfx/) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.2 | ILMOQ. Qorong'i fon, tepada savol Unbounded; markazda katta 만나서 반갑습니다 (kulrang-xira), 만 bo'g'ini pop bilan pushti yonadi, push-in boshlanadi. Zarbga tushadi. | 5. Niqobli va kinetik matn | Bu gapni o'qiy olasizmi? (4) | Savol yuqoriga niqob ortiga siljiydi, gap markazga yaqinlashadi | `pop/pop-2-269283.mp3` (0.0 s), `whoosh/simple-whoosh-02-433006.mp3` (1.0 s) |
| 2 | 1.2–3.0 | Savol «Birga o'qing»ga almashadi. 만 · 나 · 서 ketma-ket yonadi (har ~0.45 s), ostida man · na · seo bir-bir chiqadi. | 5. Niqobli va kinetik matn | Birga o'qing (2) | Harflar bo'lib kameraga yopishadi (gap qatordan o'sib keyingi sahnaga siljiydi) | `pop/pop-2-269283.mp3` x3 (har yonishda, pitch +1 yarim ton oshib), `typing/text-sound-4-30218.mp3` (romanizatsiya) |
| 3 | 3.0–4.6 | 반 · 갑 · 습 · 니 · 다 tez ketma-ket yonadi (~0.3 s), ostida ban · gap · seum · ni · da. Yonganlar pushti, qolganlar xira. Sekin push-in. | 4. Faol nuqtali ro'yxat (nuqta bo'g'indan bo'g'inga sakraydi) | (matn yo'q, faqat gap) | Gap yuqoriga ko'tarilib, tarjima uchun joy ochadi | `pop/bubble_pop_1-476367.mp3` x5 (zarbda) |
| 4 | 4.6–6.4 | Butun gap pushti yonadi: ostida mannaseo bangapseumnida, so'ng niqob ortidan o'zbekcha tarjima chiqadi. | 5. Niqobli va kinetik matn (tarjima chiziq ortidan) | Tanishganimdan xursandman (2) | Gap + tarjima telefon ekraniga yig'iladi (morf) | `whoosh/swoosh-010-352856.mp3`, `success/sfx-acceptation-363730.mp3` (tarjima tushganda) |
| 5 | 6.4–8.2 | Telefon 20° egilib, chuqurlikda suzadi; ekranda bo'lim kartasi «Salomlashish» va shu gap. Kursor kirib gapni bosadi (karta 0.95 ga siqilib qaytadi), nur ichidan yonadi. | 1. Kursor bilan UI + 2. 3D perspektivadagi suzuvchi ekran | Salomlashish (1) | Kamera ekran ichiga kiradi | `click/ui-sound-270349.mp3` (bosish), `whoosh/universfield-swoosh-023-454830.mp3` |
| 6 | 8.2–10.2 | Ekranda gaplar ro'yxati (4 ta haqiqiy gap, Hangul + romanizatsiya): nuqta biridan keyingisiga sakraydi, faol gap to'q, qolganlari xira. Chetda «88 dars · 264 gap» belgisi. | 4. Faol nuqtali ro'yxat (ref-1) | 88 dars · 264 gap (4: «88», «dars», «264», «gap») | Faol gap kattalashib shisha pillga aylanadi | `click/ui-sound-374228.mp3` x3 (nuqta sakrashida) |
| 7 | 10.2–12.0 | Shisha pill ichida binafsha-pushti shar; gap o'qilgach oltin «+XP» yuqoriga ko'tariladi, shar pushti nur bilan to'ladi. | 6. Shisha pill va nur | +XP (1) | Shar kengayib Hori yuzining joyini egallaydi | `success/success-340660.mp3` |
| 8 | 12.0–13.6 | Shar ichidan oq yo'lbars Hori chiqadi (Hangul harflari ㅇ ㅁ ㅅ unga yig'iladi), Hori Go Topic logosiga morf bo'ladi. Birinchi kadrdagi gap xira fon sifatida ortda. | 8. Logo morfi (ref-3) | Koreys tili — o'zbekcha (3) | Morf; logo kartasiga uriladi | `scifi/shine-6-268910.mp3`, `whoosh/whoosh-end-384629.mp3` |
| 9 | 13.6–15.0 | LOGO KARTASI (1.4 s). `#0B0D24` fon, logo (`public/icon.svg`; «Go Topic» nomi logotip ichida), bitta qator, havola. Sekin push-in, oxirgi kadr 1-kadrga ulanadi. | 8. Logo morfi (yakun) Hangul'dan TOPIK 6 gacha (4) + havola gotopic.up.railway.app | — | `pop/soft-pop-sfx-433612.mp3` (logo qo'nganda) |

Ekranda ≤ 4 so'z har kadrda (6-sahna eng ko'p: 4). Har sahna 1.2–2.5 s (1.2, 1.8, 1.6, 1.8, 1.8, 2.0, 1.8, 1.6, 1.4 = 15.0 s). Sahna 9: logo + bitta qator + havola (logotip yozuvi hisobga olinmaydi).

## Usullar (kamida 3 xil — 6 ta ishlatilgan)
Niqobli va kinetik matn (1-4), Faol nuqtali ro'yxat (3, 6), Kursor bilan UI (5), 3D perspektivadagi suzuvchi ekran (5), Shisha pill va nur (7), Logo morfi (8-9).

## Musiqa
Shartli ritm: ~120 bpm (0.5 s zarb). Kesishlar zarbda. Mumkin bo'lgan taglama: `music/nightfall-future-bass-music-228100.mp3` yoki WebAudio sintezi (video-brain hal qiladi); 1–3-sahnalarda bo'g'in pop'lari zarb bilan bir vaqtda.

## Ehtiyot / tekshirish ro'yxati
- Hangul faqat Noto Sans KR; Unbounded/Onest'da Hangul yo'q.
- Romanizatsiya fayldagidek, qo'shimcha tilda (inglizcha) tarjima yo'q.
- Ilova ekran maketida to'qima tugma yoki funksiya yo'q: faqat bo'lim kartasi, gaplar ro'yxati, XP (README: XP, 88 dars, 264 gap).
- Ekran matni hisobi: Hangul gap (만나서 반갑습니다) va romanizatsiya kontent hisoblanadi, ≤ 4 so'z qoidasi sarlavha/yozuvlarga tegishli.

Tahrir: (1) 9-sahna yozuvi «Go Topic · Hangul'dan TOPIK 6 gacha» (6 so'z) → «Hangul'dan TOPIK 6 gacha» (4) + havola; (2) manba qatori 36-37 → 37, «dars kartasi» → «bo'lim kartasi» (Salomlashish — bo'lim); (3) caption'da «Har darsdan XP» (README'da tasdiqlanmagan) → «XP to'plab o'rganing». Vaqtlar (jami 15.0 s), SFX yo'llari (hammasi mavjud), koreyscha gap/romanizatsiya/tarjima korean-course-data.py bilan mos — o'zgarishsiz.
- Hori «talaffuzni aytadi» deb ko'rsatilmaydi (tasdiqlanmagan); u faqat maskot va logoga morf.
- Narx, «bepul», «tez o'rganasiz» kabi va'dalar yo'q. `clash-royale-king-cry.mp3` ishlatilmaydi.
