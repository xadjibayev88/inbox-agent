# Brief — 20261128-s2206-voila-1 (Voilà!, skit «Parijda menyu»)

- Format: skit/chat. Relatable muammo (fransuzcha menyu) → Vivi AI «Parij kafesi» suhbati → buyurtma tayyor. Seriya, olov va dars yo'li g'oyasi takrorlanmaydi (20261128-voila-1 bilan farq shu).
- Funksiya (faqat haqiqiylari, apps/Salut/README.md): Vivi AI jonli ovozli suhbat, «Parij kafesi» stsenariysi (5 stsenariydan biri), mikrofon (uz/fr), fransuzcha iboralar bosilganda talaffuz qilinadi.
- Namuna: ref-5 (shisha shar, chat UI) + ref-12 (shisha so'rov qatori); prompt U1 + U3. Trend A.6 (stsenariy-skit). Tanlangan hook: #1.
- Uzunlik: 22 s, 9:16, 30 fps. 11 sahna (1.5–2.2 s) = 20.7 s + 1.3 s logo kartasi.
- Palitra: `#0B0D24` / `#12153A`, binafsha `#B49CFF`→`#7B5CF0`, pushti `#FF8FD0`. Oltin ishlatilmaydi (XP/seriya yo'q). Shrift: Unbounded (sarlavha), Onest (UI). Ikonka: `public/icon.svg`.
- Musiqa: `music/nightfall-future-bass-music-228100.mp3` (butun video; kesishlar zarbda). SFX yo'llari `apps/Salut/media/sfx/` ichida. `other/clash-royale-king-cry.mp3` ishlatilmaydi.
- Narx videoda yo'q.

## Ilmoq (0.0–1.0 s)
Qorong'i `#0B0D24` fonda fransuzcha kafe menyusi (satrlar), tepada katta Unbounded sarlavha «POV: Parijda menyu fransuzcha»; «fransuzcha» tagida pushti `#FF8FD0` chiziq. Kursor kirib, menyu satri ustida qotadi. Birinchi kadrdayoq o'qiladi, ovozsiz ham tushunarli.

## Sahnalar

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'z | O'tish | Ovoz (sfx/ ichida) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.5 | Menyu kartasi (fransuzcha satrlar, tushunarsiz taomlar) sekin push-in. Sarlavha chiziq ortidan chiqadi, «fransuzcha» pushti chiziq bilan. Kursor kirib satr ustida to'xtaydi. | Niqobli va kinetik matn; kursor bilan UI | POV: Parijda menyu fransuzcha | Kursor sekin aylanadi, menyu kartasi orqaga uzoqlashadi | `whoosh/simple-whoosh-382724.mp3` (0.0 s) |
| 2 | 1.5–3.0 | Menyu kadrga to'ladi, fransuzcha satrlar xiralashadi, kursor bitta so'z ustida qotadi, ustida shisha pill «?». | Shisha pill va nur; kursor bilan UI | Nima bu? | Menyu karta shisha telefon ramkasiga siqiladi (niqob) | `error/sfx-erreur-363728.mp3` (yumshoq, 1.6 s) |
| 3 | 3.0–4.5 | Telefon ekrani 20° egilib suzadi, tepadan Vivi mushugi shar ichida chiqadi, shisha «Vivi AI» tugmasi. Kursor bosadi (0.95 ga siqiladi). | 3D perspektivadagi suzuvchi ekranlar; kursor bilan UI | Vivi AI | Tugma shari kengayib ekranni to'ldiradi | `click/confirm-tap-394001.mp3` (3.9 s), `whoosh/swoosh-2-359826.mp3` (4.2 s) |
| 4 | 4.5–6.5 | Stsenariy tanlash paneli: faol nuqtali ro'yxat, nuqta stsenariylardan «Parij kafesi» ga sakrab qotadi; ro'yxat xira, faoli to'q. | Faol nuqtali ro'yxat; bo'lim paneli | Parij kafesi | Faol qator kengayib chat oynasiga aylanadi | `pop/soft-ui-pop-light-minimal-click-451232.mp3` (5.5 s) |
| 5 | 6.5–8.5 | Bo'sh chat, pastda shisha mikrofon shar sekin binafsha-pushti yonadi, nur halqasi kengayadi. Kursor sharni bosadi. | Shisha pill va nur; kursor bilan UI | Mikrofonni bosing | Shar tepaga ko'tarilib birinchi chat pufagiga aylanadi | `scifi/benkirb-shine-1-268902.mp3` (7.0 s), `click/ui-sound-374228.mp3` (7.8 s) |
| 6 | 8.5–10.5 | Vivi pufagi zarb bilan chiqadi: fransuzcha salom, pastda bir so'zli o'zbekcha izoh («Salom»). Pufak ostida ikkinchisi to'planadi. | 3D suzuvchi ekranlar (chat chuqurlikda suzadi); niqobli va kinetik matn | Bonjour ! | Kamera pufak ichidagi iboraga yaqinlashadi | `notify/message-envoye-iphone-apple-391098.mp3` (8.6 s), `pop/bubble-254777.mp3` (9.4 s) |
| 7 | 10.5–12.5 | Kursor fransuzcha iborani bosadi; ibora pushti chiziq bilan belgilanadi, atrofida ovoz to'lqini yoyiladi (talaffuz). | Kursor bilan UI (belgilash); shisha pill va nur | Bosing, eshiting | To'lqin ekranga yoyilib, mikrofon sharidan javob pufagi chiqadi | `pop/soft-subtle-ui-pop-sfx-348820.mp3` (10.9 s) |
| 8 | 12.5–14.5 | Mikrofon shar yonib turadi, ovoz to'lqini; foydalanuvchi pufagi kinetik yoziladi: fransuzcha buyurtma. | Niqobli va kinetik matn; shisha pill va nur | Un café, merci | Pufak yuqoriga uchib chiqadi, orqada Vivi ko'rinadi | `typing/phone-typing-333292.mp3` (12.7 s), `pop/pop-2-269283.mp3` (13.8 s) |
| 9 | 14.5–16.5 | Chat ekrani parchalanib 3 ta suzuvchi kartaga bo'linadi (README dagi 5 stsenariydan: Parij kafesi, Tanishuv, Erkin suhbat). Kartalarda matn yo'q, faqat ikonka; yozuv faqat faol «Parij kafesi» kartasida. Faol nuqta biridan boshqasiga sakraydi. | 3D suzuvchi ekranlar; faol nuqtali ro'yxat | 5 stsenariy | Kamera «Parij kafesi» kartasi orasidan o'tadi | `whoosh/universfield-swoosh-023-454830.mp3` (14.5 s), `pop/marimba-bloop-2-188149.mp3` (15.5 s) |
| 10 | 16.5–18.5 | Vivi pufagi: «Voilà !» (sehrli ishora). Stol ustida kofe va buyurtma kartasi shisha panelda paydo bo'ladi, kursor kartani bosadi. | Kursor bilan UI; shisha pill va nur | Buyurtma tayyor! | Karta binafsha-pushti nurga to'ladi, shar kichrayadi | `success/success-340660.mp3` (16.7 s) |
| 11 | 18.5–20.7 | Nurda Vivi shakli tayyorlanadi; kinetik sarlavha chiziq ortidan chiqadi, «gapiring» pushti urg'uda. Pastda bo'lim paneli: 4 ta nuqta (Intro / Muammo / Yechim / Boshlash), yozuv faqat faol oxirgisida: «Boshlash». | Bo'lim paneli; niqobli va kinetik matn; logo morfi (tayyorgarlik) | Fransuzcha gapiring, Boshlash | Vivi shar Voilà! logosiga morf | `scifi/shine-6-268910.mp3` (19.0 s), `whoosh/whoosh-end-384629.mp3` (20.3 s) |
| 12 | 20.7–22.0 | Toza logo kartasi `#0B0D24`: Voilà! logosi (`public/icon.svg`), bitta qator, havola. Oxirgi kadr 1-kadrga ulanadi (menyu kartasi logo ichidan ochiladi). | Logo morfi | Voilà! / voila-fr.up.railway.app | Loop: logo ikonkaga qisqarib 1-sahnaga | `success/game-start-317318.mp3` (20.7 s) |

Logo kartasi havolasi: voila-fr.up.railway.app

## Ishlatilgan usullar (kamida 3)
Kursor bilan UI (1, 2, 3, 5, 7, 10), 3D perspektivadagi suzuvchi ekranlar (3, 6, 9), faol nuqtali ro'yxat (4, 9), niqobli va kinetik matn (1, 6, 8, 11), shisha pill va nur (2, 5, 7, 8, 10), bo'lim paneli (4, 11), logo morfi (11, 12).

## Eslatmalar motion-dizayner uchun
- Har sahna oldingisidan yasaladi (morf, niqob, kamera o'tishi); crossfade yo'q, easing eksponensial ease-out, bouncy yo'q.
- Kirish 0.35–0.6 s, chiqish 0.25–0.4 s; bir holatda 0.5 s dan ortiq qotib turmaydi (doim sekin push-in/suzish). Kesishlar musiqa zarbida.
- Bir kadrda ≤ 4 so'z, UI matni ≥ 28 px. Sarlavha Unbounded, UI Onest. Chat pufaklaridagi fransuzcha iboralar ham 4 so'z hisobiga kiradi: faqat qisqa iboralar («Bonjour !», «Un café, merci»).
- Chat va tugmalar haqiqiy ilova ko'rinishiga yaqin bo'lsin; Vivi javobi o'zbekcha izoh bilan. Hech qanday to'qima raqam, reyting yoki «N kishi o'rgandi» kabi da'vo yo'q.
- Mikrofon ovozli suhbatda ishlaydi, subtitr va talaffuz funksiyalari ilovada bor; boshqa funksiya va'da qilinmaydi.
- Narx videoda ko'rsatilmaydi. Mualliflik huquqi bor ovoz ishlatilmaydi.
- «Buyurtma tayyor!» skit hazili: ilovada haqiqiy buyurtma funksiyasi yo'q, bu mashq natijasi ma'nosida.

Tahrir: (1) 9- va 11-sahnalarda ekrandagi matn 4 so'zdan oshardi (3 karta nomi, 4 bo'lim yozuvi) — kartalar ikonka, panel nuqta bo'ldi, faqat faol yozuv qoldi; (2) 2-sahnadagi «?!» -> «?», 6-sahnada izoh bitta so'z («Salom»), 1-sahna o'tishi soddalashtirildi; (3) caption.txt dan narx olib tashlandi (README da standart narx 49 000, brand.md da 69 000 — ziddiyat), ✅ foyda qatorlari va «havola profilda» qo'shildi. Vaqt (jami 22.0 s, har sahna 1.2–2.5 s) va barcha 18 SFX yo'li (click/ ham) tekshirildi — to'g'ri.
