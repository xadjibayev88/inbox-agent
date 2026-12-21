# Brief — 20261221-gotopic-1 (Go Topic, «Ismingiz?» izoh-o'yini, 20 s, 9:16)

Hook: «Ismingiz?» + 이름 (tanlangan, hooks.md #1). Palitra: ilova (tungi `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0`). Shriftlar: Unbounded / Onest / Noto Sans KR.
Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3` (kesishlar zarbda).
Faqat ism: familiya/sana yo'q. 12-20 dagi AZIZ takrorlanmaydi.

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'z | O'tish | Ovoz (media/sfx/) |
|---|---|---|---|---|---|---|
| 1 | 0.0–2.5 | Qorong'i fon. Katta «Ismingiz?» + yonida 이름. Tartibsiz harflar (A N I M D A) niqob ortidan chiqib, zarbda 마디나 ga almashadi (harf doimiy scale/rotate qilmaydi, faqat almashish) | Niqobli va kinetik matn | Ismingiz? · 이름 · 마디나 (3 blok) | harflar keyingi sahnaga yig'iladi | whoosh/quick-double-swish-sfx-230502.mp3; pop/bubble_pop_1-476367.mp3 |
| 2 | 2.5–4.7 | Kursor kirib «Madina» yozadi, bosadi; harflar bo'linib 마디나 bo'ladi | Kursor bilan UI | Madina · 마디나 (2) | harflar bo'linib keyingi ism harflariga | click/ui-sound-270349.mp3 |
| 3 | 4.7–6.9 | «Jasur» tartibsiz harflardan 자수르 ga ochiladi | Niqobli va kinetik matn | Jasur · 자수르 (2) | niqob chizig'i orqali | whoosh/glitch-fx-transitions-8-311809.mp3 |
| 4 | 6.9–9.1 | «Dilnoza» → 딜노자 | Niqobli va kinetik matn | Dilnoza · 딜노자 (2) | Hangul harflar ㅇ ㅁ ㅅ shakllariga bo'linadi | pop/bubble_pop_1-476367.mp3 |
| 5 | 9.1–11.4 | Shakllar sarlavha atrofida halqa bo'lib aylanadi va yig'iladi; markazda «Izohga yozing» | Sarlavha atrofidagi halqa | Izohga yozing (2) | halqa izoh maydoniga torayadi | whoosh/quick-double-swish-sfx-230502.mp3 |
| 6 | 11.4–13.7 | Kursor izoh maydoniga «Ismingiz» yozadi, yuborish tugmasi 0.95 ga siqilib qaytadi | Kursor bilan UI | Javob beramiz (2) | maydon Hori chatiga o'sadi | click/ui-sound-270349.mp3 |
| 7 | 13.7–16.1 | Hori ustoz chati (Tutor ekrani, «Hori ustoz» sarlavhasi): foydalanuvchi pufagi «Ismim Madina», Hori pufagi 마디나. Pufaklar namoyish, ilovaning haqiqiy javobi emas (pastga qarang) | Kursor bilan UI | Hori'dan so'rang (2) | ekran 15° egilib suzadi, keyin ketadi | pop/bubble-254777.mp3 |
| 8 | 16.1–18.5 | Kursor izohdagi «@» ni bosadi, do'st chipi chiqadi | Kursor bilan UI | Do'stingizni belgilang (2) | chip logo shariga aylanadi | click/ui-sound-270349.mp3 |
| 9 | 18.5–20.0 | Shar Go Topic logosiga morf (`public/icon.svg`); ostida havola. Oxirgi kadr 1-kadrdagi «Ismingiz?» ga ulanadi (loop) | Logo morfi | Go Topic · gotopic.up.railway.app | — | success/success-340660.mp3 |

Usullar: Niqobli va kinetik matn, Kursor bilan UI, Sarlavha atrofidagi halqa, Logo morfi (4 xil, ≥3 shart bajarildi).
Ekran so'zi: har kadrda ≤4 (eng ko'pi 1-sahna: 3 blok). Sahnalar 2.2–2.5 s, logo 1.5 s, jami 20.0 s.

## Faktlar va manba
- Hangul yozilishi (Madina 마디나, Jasur 자수르, Dilnoza 딜노자): fakt-tekshiruvchi veb-qidiruvga ruxsat olmadi → UNVERIFIED (ehtimol to'g'ri, tovushlar mos). Ilova kodida bu ismlarning Hangul varianti yo'q, ya'ni «o'zimiz yozdik». Nashrdan oldin koreys tilini biladigan odam tekshirsin.
- Ilovada alohida «ism→Hangul» ekrani YO'Q (job.json dagi shu band o'rniga). Ilova sahnasi faqat Hori AI ustoz (Tutor.tsx, «Hori ustoz»). Hori'ning shu so'rovga haqiqiy javobi tekshirilmagan: sahna 7 ni haqiqiy ekran yozuvi bilan almashtirish yoki «namoyish» deb qoldirish kerak; videoda «Hori yozib beradi» deb va'da qilinmaydi, faqat «Hori'dan so'rang».
- Hori AI — Super obuna (69 000 so'm/oy, brand.md); tavsifda aytiladi. Darslar bepul.
- «Javob beramiz» = izohda jamoa qo'lda javob beradi (Hangul ism), ilova funksiyasi emas.

Tahrir: (1) hook 2.5 s ga uzaytirildi — harf almashishi 1 s da sig'maydi, ilmoq esa 1-kadrdan boshlanadi; (2) «ism→Hangul ekrani» Hori chatiga almashtirildi, chunki kodda yo'q; (3) ekran so'zlari ≤4 ga keltirildi, ovoz fayllari haqiqiy nomlar bilan.
