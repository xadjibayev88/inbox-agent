# Brief — «Seriyangiz necha kun?» + 파이팅 (gotopic, 20 s, 9:16)

Palitra: ilova (tungi `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0`; oltin faqat seriya/XP). Shriftlar: Unbounded / Onest / Noto Sans KR. Ekranlar — ilovaning haqiqiy ekran yozuvi telefon maketida (3D egilgan). Hangul va raqamlar qimirlamaydi; faqat telefon/karta/halqa harakatlanadi. Qo'shiq audiosi YO'Q, guruh nomi/logotipi YO'Q, raqib/«do'stingiz o'tib ketdi» YO'Q (liga raqiblari bot).
Manba (kod): `src/App.tsx` — yuqori panelda seriya (olovcha+raqam), «Kunlik seriya» (hafta chizig'i), «Kunlik maqsad» (X/Y XP), «… liga» paneli, tab «Turnir»; `2x` belgisi (bolt) XP kuchaytirgichi faol bo'lganda chiqadi.
Muhim: 2x XP o'yinlarda avtomatik EMAS — do'kondan Hori (100) evaziga 15 daqiqalik kuchaytirgich (`game.ts`). Shuning uchun ekranda faqat «2x» belgisi; narx va «o'yinlarda» da'vosi yo'q.
Lug'at: 파이팅 ✔ (korean-dictionary-source.jsonl: «good luck!; go for it!, go!, come on!»). job.json dagi «화이팅» lug'atda yo'q — ekranda 파이팅 (imlo almashtirildi). «Qani, olg'a!» — erkin tarjima.
Ekranda raqam: faqat o'zgaruvchan seriya sanagichi va izohdagi misol «7»; «+XP» belgisi miqdorsiz.

| Vaqt (s) | Ko'rinadi | Usul (MOTION.md) | Ekran so'zlari (≤4) | O'tish | Ovoz (media/sfx/) |
|---|---|---|---|---|---|
| 0.0–2.0 | Qorong'i fon, telefon 20° egilib suzadi; seriya olovchasi, raqam sanaladi; katta «Seriyangiz necha kun?», orqada xira 파이팅 | 3D suzuvchi ekranlar + Niqobli va kinetik matn | «Seriyangiz necha kun?» + 파이팅 (4) | telefon kameraga yaqinlashadi | whoosh/simple-whoosh-02-433006.mp3 |
| 2.0–4.0 | Kursor olovchani bosadi → «Kunlik seriya» paneli, hafta chizig'i bir-bir to'ladi | Kursor bilan UI | «Kunlik seriya» (2) | ekran yon tomonga suzadi | click/confirm-tap-394001.mp3 |
| 4.0–6.0 | «Kunlik maqsad» chizig'i oltin to'ladi, «+XP» | Kursor bilan UI + Bo'lim paneli (Seriya·XP·Turnir·So'z, faol nuqta) | «Kunlik maqsad», «+XP» (3) | panel nuqtasi sakraydi | pop/pop-331049.mp3 |
| 6.0–8.0 | «Turnir» tabi ochiladi, liga paneli (haqiqiy ekran), faqat o'z XP'ingiz | 3D suzuvchi ekran + Bo'lim paneli | «Turnir», «liga» (2) | kamera ekranlar orasidan o'tadi | whoosh/swoosh-2-359826.mp3 |
| 8.0–10.0 | Yuqori panelda «2x» bolt belgisi yonadi, shisha pill ichida nur | Shisha pill va nur | «2x XP» (2) | pill kengayib so'z kartasiga aylanadi | scifi/shine-6-268910.mp3 |
| 10.0–12.4 | Kunlik so'z kartasi: katta 파이팅, ostida «qani, olg'a!» | Niqobli va kinetik matn (Hangul qimirlamaydi, karta niqob ortidan chiqadi) | «Bugungi so'z», 파이팅, «olg'a!» (4) | karta halqaga bo'linadi | pop/ui-pop-sound-316482.mp3 |
| 12.4–14.8 | Seriya, XP, liga, so'z kartalari markaz atrofida aylanib yig'iladi | Sarlavha atrofidagi halqa | «Har kun — bitta so'z» (4) | halqa izoh maydoniga yig'iladi | whoosh/whoosh-end-384629.mp3 |
| 14.8–17.2 | Kursor izoh maydoniga seriya kuni raqamini yozadi (misol «7») | Kursor bilan UI | «Seriya kuningiz?» (2) | matn yuqoriga | typing/keyboard-typing-fast-371229.mp3 |
| 17.2–18.8 | «Saqlab qo'ying» belgisi bosiladi (to'ladi) | Kursor bilan UI + Shisha pill | «Bugungi so'zni saqlang» (3) | belgi shar bo'ladi | click/confirm-tap-394001.mp3 |
| 18.8–20.0 | Shar Go Topic logosiga morf; ostida havola; oxirgi kadr 1-kadrga ulanadi | Logo morfi | «Go Topic», gotopic.up.railway.app | — | success/success-340660.mp3 |

Usullar: 7 xil (kamida 3). Sahnalar 2.0/2.0/2.0/2.0/2.0/2.4/2.4/2.4/1.6/1.2 s = 20 s. Statik kadr yo'q (sekin push-in). Musiqa: `media/sfx/music/nightfall-future-bass-music-228100.mp3`, qo'shiqsiz, kesishlar zarbda.
Eslatma: ekranda narx, «Super», raqib ismi, ligadagi o'rin raqami yo'q. Hori ishtirok etmaydi.
