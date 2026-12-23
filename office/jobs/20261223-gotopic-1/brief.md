# Brief — 20261223-gotopic-1 (Go Topic, «So'zingiz?» o'yini, 20 s, 9:16)

Hook: «Qaysi so'z kerak?» + 말 (hooks.md Go Topic #2). Palitra: tungi `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0`, oltin `#FFD23F`. Shriftlar: Unbounded / Onest / Noto Sans KR.
Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (kesishlar zarbda). Harflar qimirlamaydi: faqat niqobli almashish, doimiy scale/rotate yo'q. Ismim mexanikasi aralashmaydi.
Ekran so'zi hisobi: o'zbekcha so'z=1, Hangul=1, havola=1 blok.

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'z | O'tish | Ovoz (media/sfx/) |
|---|---|---|---|---|---|---|
| 1 | 0.0–2.0 | Qorong'i fon, katta «Qaysi so'z kerak?» + 말; ostida 3 bo'sh plita | Niqobli va kinetik matn | Qaysi so'z kerak? · 말 (4) | plitalar markazga yig'iladi | whoosh/quick-double-swish-sfx-230502.mp3 |
| 2 | 2.0–3.4 | Shisha pill: «Izohga yozing», yumshoq nur | Shisha pill va nur | Izohga yozing (2) | pill plitalar qatoriga o'sadi | pop/bubble_pop_1-476367.mp3 |
| 3 | 3.4–9.4 | Uch plita ketma-ket (2.0 s): o'zbekcha so'z 0.8 s turadi, zarbda niqob bilan koreyscha so'zga almashadi: sevgi→사랑, do'st→친구, omad→행운. Faol plita yonadi, qolganlari xira nuqta | Faol nuqtali ro'yxat + Niqobli va kinetik matn | faqat faol plita: so'z+Hangul (2) | oxirgi plita qidiruv maydoniga cho'ziladi | click/ui-sound-270349.mp3 har almashishda |
| 4 | 9.4–15.2 | Telefon ekrani: Lug'at, kursor qidiruv maydoniga «sevgi» yozadi, natija 사랑 chiqadi; yuqorida sanagich 0→30 000 | Kursor bilan UI + Shisha pill va nur | 30 000 so'z · sevgi (3) | ekran yuqoriga ketadi | pop/bubble-254777.mp3 |
| 5 | 15.2–18.2 | Kursor izoh maydoniga bitta so'z yozadi, yuborish tugmasi 0.95 ga siqilib qaytadi | Kursor bilan UI | So'zingizni izohga yozing (4) | maydon sharga torayadi | click/ui-sound-270349.mp3 |
| 6 | 18.2–20.0 | Shar Go Topic logosiga morf (`public/icon.svg`), ostida havola; oxirgi kadr 1-kadrga ulanadi (loop) | Logo morfi | Go Topic · gotopic.up.railway.app (2) | — | success/success-340660.mp3 |

Usullar: Niqobli va kinetik matn, Shisha pill va nur, Faol nuqtali ro'yxat, Kursor bilan UI, Logo morfi (≥3 shart bajarildi).
Vaqt: sahnalar 1.4–6.0 s; 3-sahnada 3 zarb × 2.0 s; jami 20.0 s. Ekranda hech qachon > 4 so'z.
Ovoz (voice.txt): oxirida «So'zingizni izohga yozing» ovozda ham aytiladi (job talabi).
O'yin ekani: 2-sahnada «Izohga yozing», tavsifda aytiladi.

## Faktlar va manba
- Lug'atda (`content/dictionary/korean-dictionary-source.jsonl`) tasdiqlandi: 사랑 «love», 친구 «friend», 행운 «good luck».
- Ilovada Lug'at ekrani va qidiruv bor (`src/screens/Dictionary.tsx`: «30 000 ta koreyscha so'z», placeholder «Qidiring: 사랑, sevgi yoki love»). 4-sahnada «sevgi» yozish haqiqiy funksiya; natija 사랑.
- «Yozib beramiz» = izohda jamoa javob beradi, ilova funksiyasi emas. Tavsifda shunday aytilgan.
- Fakt-tekshiruvchi ishlatilmadi (veb-qidiruv yo'q); yangi da'vo yo'q.
