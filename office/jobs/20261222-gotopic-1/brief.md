# Brief — 20261222-gotopic-1 (Go Topic, «Raqamingiz?» o'yini, 20 s, 9:16)

Hook: «Raqamingiz?» + 이름 (hooks.md #1). Palitra: tungi `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0`, oltin `#FFD23F`. Shriftlar: Unbounded / Onest / Noto Sans KR.
Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (kesishlar zarbda). Faqat BITTA raqam (tug'ilgan kun oxirgi raqami); to'liq sana/familiya so'ralmaydi. Harflar qimirlamaydi: faqat almashish/niqob, doimiy scale/rotate yo'q.
Ekran so'zi hisobi: raqam=1, Hangul=1, ma'no=1; havola=1 blok.

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'z | O'tish | Ovoz (media/sfx/) |
|---|---|---|---|---|---|---|
| 1 | 0.0–2.0 | Qorong'i fon, katta «Raqamingiz?» + 이름; ostida 0–9 plitalari | Niqobli va kinetik matn | Raqamingiz? · 이름 (2) | plitalar markazga yig'iladi | whoosh/quick-double-swish-sfx-230502.mp3 |
| 2 | 2.0–3.4 | Shisha pill: «Bu o'yin» + «oxirgi raqam», ichida yumshoq shar | Shisha pill va nur | Bu o'yin · oxirgi raqam (3) | pill plitalar to'riga o'sadi | pop/bubble_pop_1-476367.mp3 |
| 3 | 3.4–11.4 | 10 katakli to'r; faol katak zarbda (0.8 s) raqamdan ism+ma'noga almashadi, qolgan kataklar xira, faqat raqam. 0 하늘 osmon · 1 하나 bir · 2 바다 dengiz · 3 별 yulduz · 4 봄 bahor · 5 나래 qanot · 6 가람 daryo · 7 다솜 sevgi · 8 아름 go'zallik · 9 슬기 donolik | Faol nuqtali ro'yxat + Niqobli va kinetik matn | faqat faol katak: raqam+Hangul+ma'no (3) | nuqta keyingisiga sakraydi; oxirida to'r telefonga yig'iladi | click/ui-sound-270349.mp3 har katakda; whoosh/glitch-fx-transitions-8-311809.mp3 oxirida |
| 4 | 11.4–13.5 | Telefon 15° egilib suzadi: Hori ustoz chati, «Ismim Madina» → 마디나. Ilovada «ism→Hangul» ekrani YO'Q: namoyish | 3D suzuvchi ekran + Kursor bilan UI | Hori'dan so'rang (2) | ekran ketadi | pop/bubble-254777.mp3 |
| 5 | 13.5–16.0 | Kursor izohga bitta raqam «7» yozadi, yuborish tugmasi 0.95 ga siqilib qaytadi | Kursor bilan UI | Raqamni yozing · ismingiz (3) | maydon chipga torayadi | click/ui-sound-270349.mp3 |
| 6 | 16.0–18.5 | Kursor «@» ni bosadi, do'st chipi chiqadi; chip sarlavha atrofida halqa bo'lib aylanib yig'iladi | Kursor bilan UI + Sarlavha atrofidagi halqa | Do'stingizni belgilang (2) | halqa logo shariga morf | notify/happy-message-ping-351298.mp3 |
| 7 | 18.5–20.0 | Shar Go Topic logosiga morf (`public/icon.svg`), ostida havola; oxirgi kadr 1-kadrga ulanadi (loop) | Logo morfi | Go Topic · gotopic.up.railway.app (2) | — | success/success-340660.mp3 |

Usullar: Niqobli va kinetik matn, Shisha pill va nur, Faol nuqtali ro'yxat, 3D suzuvchi ekran, Kursor bilan UI, Sarlavha atrofidagi halqa, Logo morfi (≥3 shart bajarildi).
Vaqt: sahnalar 1.4–2.5 s, faqat 3-sahna 8.0 s: ichida 10 zarb (0.8 s/katak), katakda faqat faol matn ko'rinadi (16-dekabr darsi: 1.2 s/karta 10 ta katakka 12 s kerak bo'lardi, 20 s ga sig'maydi — shuning uchun tezroq ritm, xavf: o'qishga ulgurish; render sinab ko'rilsin). Logo 1.5 s. Jami 20.0 s.
O'yin ekani: 2-sahnada «Bu o'yin» va tavsifda aytiladi.

## Faktlar va manba
- Lug'atda (`content/dictionary/korean-dictionary-source.jsonl`) tasdiqlandi: 하늘 «sky», 하나 «one», 바다 «sea, ocean», 별 «star», 봄 «spring», 나래 «wing», 가람 «river». Ism sifatida ishlatilishi umumiy ma'lum, lekin «ism ma'nosi» lug'at izohi emas.
- 다솜 (sevgi), 아름 (go'zallik; lug'atda «armful»), 슬기 (donolik): lug'atda mos ma'no yo'q — «o'zimiz yozdik», nashrdan oldin koreys tilini biladigan odam tekshirsin (UNVERIFIED).
- Fakt-tekshiruvchi veb-qidiruvsiz UNVERIFIED qaytaradi: ism ma'nolari faqat «o'yin», «sizning ismingiz» deb va'da qilinmaydi.
- Ilovada «ism→Hangul» ekrani yo'q (Onboarding faqat ism so'raydi). 4-sahna — Hori chati namoyishi; «Hori yozib beradi» va'dasi yo'q. Hori AI — Super (69 000 so'm/oy), faqat tavsifda.
- «Yozib beramiz» = izohda jamoa javob beradi, ilova funksiyasi emas.
