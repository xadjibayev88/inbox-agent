# Brief — 20261129-s0252-gotopic-2 (Go Topic, 22 s, 9:16)

**G'oya:** POV skit «K-dramani subtitrsiz tushundingiz» → kursor so'zni bosadi → lug'at kartasi (+XP) → Hori AI suhbat → 30 000 so'z → logo.
**Funksiya:** Hori AI ustoz (Super obuna) bilan matnli va ovozli suhbat + 30 000 so'zlik lug'at.
**Manbalar:** trend A.6 skit + C.14 oqibat hikoyasi (`brain/trends.md`); hook Go Topic #2 POV, tanlangan variant 2 (`hooks.md` shu papkada); ref-5 (shisha shar, chat UI), ref-12 (shisha qator); prompt U1 «haqiqiy ekran + sahna rejasi» (`brain/prompts.md`).
**Musiqa:** `media/sfx/music/nightfall-future-bass-music-228100.mp3`. Kesishlar zarbga tushadi; hisoblagichdan oldin (16.4 s) riser boshlanib, 19.2 s da cho'qqiga chiqadi.
**Palitra:** faqat ilova palitrasi (`#0B0D24`, `#12153A`, binafsha `#B49CFF`, pushti `#FF8FD0`, oltin `#FFD23F` faqat XP uchun). Shriftlar: Unbounded, Onest, Hangul uchun Noto Sans KR.

## Ilmoq (0–1.2 s)
Qorong'i drama kadri. Pastdagi titr chizig'i niqob bilan yo'qoladi. Qahramon gapidagi **괜찮아요** pushti nur bilan yonadi. Tepada: **«Bu so'z nima degani?»** (0.3 s gacha to'liq chiqib bo'ladi, ilmoq birinchi 1 s ichida).

## Koreyscha matn (faqat kurs ma'lumotidan)
`apps/gotopic/scripts/korean-course-data.py`:
- 40-qator, «Salomlashish»: `("네, 괜찮아요.", "ne, gwaenchanayo.", "Ha, hechqisi yo'q.")`: drama gapi va karta.
- 110-qator, «Savol so'zlari»: `("왜 한국어를 배워요?", "wae hangugeoreul baewoyo?", "Nega koreys tilini o'rganasiz?")`: Hori savoli.
- 91-qator, «Fe'llar»: `("영화를 봐요.", "yeonghwareul bwayo.", "Kino ko'raman.")`: foydalanuvchi javobi.

Izoh: job.json dagi «그래» kurs ma'lumotida yo'q, shuning uchun 괜찮아요 bilan almashtirildi (drama uchun tabiiy, kursda bor). Kartada faqat yuqoridagi gap, romanizatsiya va tarjima beriladi. Lug'at izohi yoki XP soni to'qilmaydi: faqat «+XP» yoziladi, raqam qo'yilmaydi.

## Sahnalar

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'zlar | O'tish | Ovoz (`media/sfx/`) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.2 | Qorong'i drama kadri, titr chizig'i niqob ortiga siljib yo'qoladi; «네, **괜찮아요**.» Noto Sans KR 900, 괜찮아요 pushti nurda; sekin push-in | 5. Niqobli va kinetik matn | Bu so'z nima degani? | Kesish zarbda (start) | `whoosh/glitch-fx-transitions-8-311809.mp3` (0.0), `scifi/benkirb-shine-1-268902.mp3` (0.6) |
| 2 | 1.2–3.0 | Kursor kirib 괜찮아요 ni bosadi (0.95 siqilib qaytadi). So'zdan karta 20° egilib suzib chiqadi: «네, 괜찮아요.» / *ne, gwaenchanayo.* / «Ha, hechqisi yo'q.»; oltin «+XP» uchadi | 1. Kursor bilan UI + 2. 3D suzuvchi ekran | (yo'q: kartaning o'zi javob) | So'z kartaga morf bo'ladi | `click/mouse-click-290204.mp3` (1.5), `pop/ui-pop-up-2-197887.mp3` (1.7), `success/sfx-acceptation-363730.mp3` (2.4, +XP) |
| 3 | 3.0–5.0 | Karta to'liq kadrga yaqinlashadi; romanizatsiya karaoke: ne · gwaen · chan · a · yo, har bo'g'in zarbda yonadi va ustidagi Hangul bo'g'ini (네 · 괜 · 찮 · 아 · 요) ko'tariladi | 5. Niqobli va kinetik matn | Bo'g'inma-bo'g'in o'qing | Kamera karta orqasiga o'tadi | `pop/bubble_pop_1-476367.mp3` (har bo'g'inda, 5 marta) |
| 4 | 5.0–7.0 | Kamera orqaga chiqadi: 3D chuqurlikda uchta ilova ekrani suzadi (Darslar xaritasi, Lug'at, Hori). Kamera ular orasidan Hori ekraniga uchadi | 2. 3D perspektivadagi suzuvchi ekranlar | Hammasi bitta ilovada | Kamera o'tishi | `whoosh/whoosh-velocity-383019.mp3` (5.0) |
| 5 | 7.0–9.0 | Hori ekrani to'liq kadrga o'sadi. Markazda shisha mikrofon pill, ichida binafsha-pushti shar yonadi; burchakda kichik **Super** belgisi (doim ko'rinadi, 7.0–17.4) | 6. Shisha pill va nur | Hori AI ustoz | Ekran urilib kattalashadi | `scifi/shine-6-268910.mp3` (7.2) |
| 6 | 9.0–11.2 | Hori pufagi zarb bilan tushadi: «왜 한국어를 배워요?»; ostida karaoke: *wae hangugeoreul baewoyo?*, so'ng shu qator o'rnida o'zbekchaga morf: «Nega koreys tilini o'rganasiz?» (ikki qator bir vaqtda turmaydi) | 1. Kursor bilan UI (chat) + 5. kinetik matn | Hori so'raydi | Pufak zarbda tushadi | `notify/happy-message-ping-351298.mp3` (9.1) |
| 7 | 11.2–13.4 | Kursor/klaviatura: «영화를 봐요.» yoziladi, yuborish tugmasi bosiladi, pufak uchib chiqadi; tagida *yeonghwareul bwayo.*, so'ng shu qator o'rnida «Kino ko'raman.» | 1. Kursor bilan UI | Siz javob berasiz | Pufak yuqoriga uchadi | `typing/iphone-keyboard-typing-sound-effect-336778.mp3` (11.3), `notify/message-envoye-iphone-apple-391098.mp3` (12.8) |
| 8 | 13.4–15.4 | Chat yon tomonga suriladi, ikki shisha pill chiqadi: «Matnli suhbat» va «Ovozli suhbat»; mikrofon shari yana yonadi | 6. Shisha pill va nur | Matn yoki ovoz | Shisha qator gorizontal suriladi (ref-12) | `pop/soft-ui-pop-light-minimal-click-451232.mp3` (13.6, 14.0) |
| 9 | 15.4–17.4 | Ro'yxat: Hangul imlosi · Kelishiklar · Hurmat shakllari; nuqta biridan boshqasiga sakraydi, faol qator yorug', qolganlari xira | 4. Faol nuqtali ro'yxat | Imlo, kelishik, hurmat | Nuqta keyingi sahnaga sakraydi | `click/ui-sound-374228.mp3` (har sakrashda, 3 marta), `scifi/sci-fi-sfx-7-350834.mp3` (16.4, riser boshlanadi) |
| 10 | 17.4–19.6 | Hisoblagich 0 → 30 000 sanaladi (Unbounded 900); atrofida kursdagi so'zlar halqa bo'lib aylanadi: 나무, 바다, 커피, 나비, 사자, 포도 | 3. Sarlavha atrofidagi halqa | 30 000 so'z | Halqa ichkariga yig'iladi | `success/success-340660.mp3` (19.2) |
| 11 | 19.6–20.8 | Halqa sharga yig'iladi, shar oq yo'lbars Hori'ga, so'ng Go Topic logosiga morf bo'ladi | 8. Logo morfi | (yo'q: toza morf) | Morf | `whoosh/whoosh-end-384629.mp3` (19.6) |
| 12 | 20.8–22.0 | Logo kartasi: `#0B0D24` fon, logo (`public/icon.svg`), ostida bitta qator va havola. Toza kadr | 8. Logo morfi (yakun) | Darslar bepul · gotopic.up.railway.app | Oxirgi kadr 1-kadr qorong'iligiga ulanadi | `scifi/freesound_community-appearance-effect-6733.mp3` (20.8) |

Usullar: 1, 2, 3, 4, 5, 6, 8 (7 xil; job.json dagi 5 usulning hammasi bor).
Sahnalar 1.2–2.2 s, jami 22.0 s; logo kartasi 1.2 s.

## Faktlar (tekshirilgan, `brand.md` / README)
- 30 000 so'zlik lug'at; darslar bepul; Super obuna 69 000 so'm/oy (videoda narx ko'rsatilmaydi).
- Hori AI ustoz **Super obunada**: matnli va ovozli suhbat; Hangul imlosi, kelishiklar va hurmat shakllarini tekshiradi. «Super» belgisi Hori sahnalarida (7.0–17.4) ko'rinib turadi.
- Hori talaffuzni tuzatadi degan va'da **yo'q**: ekranda ham, tavsifda ham.
- Havola: https://gotopic.up.railway.app

## Motion-dizaynerga eslatma
- Drama kadri haqiqiy serial emas: o'zimiz chizgan qorong'i sahna (silueta + titr chizig'i), birovning kadri yoki personaji ishlatilmaydi.
- Ilova ekranlari (darslar xaritasi, lug'at, Hori chat) imkon qadar haqiqiy UI ko'rinishida, liquid glass uslubida.
- `other/clash-royale-king-cry.mp3` ishlatilmaydi.

Tahrir: (1) «Super» belgisi oralig'i 7.0–17.4 ga tenglashtirildi (jadvalda 15.4 edi, Faktlar bilan zid; 9-sahnadagi imlo/kelishik/hurmat tekshiruvi ham Super funksiyasi). (2) Ortiqcha ekran matni olib tashlandi: 2-sahna «Mana javobi» va 11-sahna «Darslar bepul» (yakuniy kadrga ko'chdi, logo kartasi: «Darslar bepul · gotopic.up.railway.app»); 6–7-sahnada romanizatsiya va tarjima bir kadrda emas, ketma-ket morf. (3) Riser 16.4 s ga surildi (hisoblagichdan oldin, MOTION.md); koreyscha uch gap va halqadagi 6 so'z kurs ma'lumotiga aynan mos, o'zgarmadi.
