# Brief — 20261128-voila-1 (Voilà!)

- Funksiya: kunlik seriya (olov), 5 daqiqalik dars, A1 → C2 dars yo'li
- Namuna: ref-14 (egasining eng yoqqani, bitta funksiyaga 15 s reklama; brain/memory.md) + ref-6 (nuqta shaklga aylanadi). Eslatma: `media/motion-examples/` da ref-14.jpg fayli yo'q (ref-1…12 bor); tuzilma memory.md tavsifidan olindi.
- Prompt-kutubxonadan: ishlatilmadi.
- Uzunlik: 18 s, 9:16, 30 fps. Davomiylik 18 s ga mos: 9 sahna + 1.5 s logo.
- Palitra: tungi `#0B0D24` / `#12153A`, binafsha `#B49CFF`→`#7B5CF0`, pushti `#FF8FD0`, seriya/XP oltin `#FFD23F`. Shrift: Unbounded (sarlavha), Onest (UI). Ikonka: `public/icon.svg`.
- SFX asosi: `apps/Salut/media/sfx/` (quyida papka ichidagi yo'l). Musiqa: `music/nightfall-future-bass-music-228100.mp3` (butun video, zarbda kesishlar). `other/clash-royale-king-cry.mp3` ishlatilmaydi.

## Ilmoq (0.0–1.0 s)
Qorong'i ekranda tepadan bildirishnoma tushadi: katta «Seriyang o'chmoqda!», yonida oltin olov; birinchi kadrdayoq o'qiladi, 0.3 s da notify ovozi.

## Sahnalar

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'z | O'tish | Ovoz (sfx/ ichida) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.5 | Qorong'i fon, tepadan shisha bildirishnoma tushadi: Voilà! ikonkasi + matn. Olov kichik tebranadi, sekin push-in. | Niqobli va kinetik matn; shisha pill va nur | Seriyang o'chmoqda! | Ikonka kattalashib ekranni to'ldiradi (morf) | `notify/new-notification-012-363675.mp3` |
| 2 | 1.5–3.0 | Ikonka ekranni to'ldiradi, binafsha-pushti nur; ostida kursor kirib keladi. | Kursor bilan UI; logo/ikonka kengayishi | Voilà! | Kursor bosadi, ikonka dars ekraniga ochiladi (niqob) | `whoosh/whoosh-velocity-383019.mp3` |
| 3 | 3.0–5.0 | Kursor «Boshlash» tugmasini bosadi (0.95 ga siqiladi), dars ekrani 20° egilib suzadi, tepada 5:00 taymer. | Kursor bilan UI; 3D suzuvchi ekran | 5 daqiqa | Ekran chapga siljib, so'z plitalari ichkaridan uchadi | `click/ui-sounds-pack-2-sound-1-358893.mp3` |
| 4 | 5.0–7.0 | So'z plitalari (fransuzcha so'zlar pushti chiziq bilan) javob qatoriga uchib o'rnashadi; kursor oxirgisini belgilaydi. | Kursor bilan UI (belgilash); kinetik matn | Bonjour (faqat 1 ta so'z, ekranda matn ≤ 3 so'z) | Javob to'g'ri: yashil emas, oltin nur portlamasdan yoyiladi, kadr olovga yaqinlashadi | `pop/soft-ui-pop-light-minimal-click-451232.mp3`, `success/success-340660.mp3` |
| 5 | 7.0–9.0 | Katta olov o'rtada, raqam 364 dan 365 ga aylanadi (raqam barabani), +XP oltin. | Niqobli va kinetik matn (raqam almashinuvi); shisha pill | 365 kun | Olov nuqtaga torayadi (ref-6), nuqta sakrab yo'lning birinchi tuguniga aylanadi | `scifi/shine-6-268910.mp3` |
| 6 | 9.0–11.5 | Dars yo'li xaritasi: tugunlar 3D perspektivada suzadi, kamera ular orasidan o'tadi; faol nuqta A1 dan C2 gacha sakraydi. | 3D suzuvchi ekranlar; faol nuqtali ro'yxat; bo'lim paneli | A1 → C2 | Kamera oxirgi tugun (C2) ichiga kiradi | `whoosh/swoosh-2-359826.mp3`, `pop/marimba-bloop-2-188149.mp3` |
| 7 | 11.5–13.5 | «Har kuni» sarlavhasi markazda, atrofida dars kartalari (so'z, ovoz, test) halqa bo'lib aylanadi va yig'iladi. | Sarlavha atrofidagi halqa | Har kuni 5 daqiqa | Kartalar bitta nuqtaga yig'ilib uriladi, ekran pushti nurda yonadi | `whoosh/victorabdo-spin-232536.mp3` |
| 8 | 13.5–15.0 | Kinetik yozuv: harflar chiziq ortidan chiqadi, «saqla!» pushti urg'uda; kursor bosadigan shisha tugma. | Niqobli va kinetik matn; shisha pill | Seriyani saqla! | Tugma shari kengayadi va Vivi ko'rinishini oladi | `click/confirm-tap-394001.mp3` |
| 9 | 15.0–16.5 | Vivi mushugi shar ichidan ko'rinadi, biroz suzadi; tagida bo'lim paneli: Intro / Muammo / Yechim / Boshlash oxirgisi faol. | Bo'lim paneli; logo morfi (tayyorgarlik) | Vivi AI ustoz | Vivi shakli Voilà! logosiga morf (ref-3/ref-6) | `scifi/benkirb-shine-1-268902.mp3` |
| 10 | 16.5–18.0 | Toza logo kartasi `#0B0D24` fonda: Voilà! logosi, bitta qator, havola. Oxirgi kadr 1-kadrga ulanadi (olov uchqunsiz miltillaydi). | Logo morfi | Darslar bepul | Loop: logo ikonkaga qisqarib 1-sahnaga | `success/game-start-317318.mp3` |

Logo kartasi havolasi: voila-fr.up.railway.app

## Ishlatilgan usullar (kamida 3)
Kursor bilan UI (2, 3, 4, 8), 3D perspektivadagi suzuvchi ekranlar (3, 6), sarlavha atrofidagi halqa (7), niqobli va kinetik matn (1, 5, 8), shisha pill va nur (1, 8), faol nuqtali ro'yxat (6), bo'lim paneli (9), logo morfi (9, 10).

## Eslatmalar motion-dizayner uchun
- Har sahna oldingisidan yasaladi; crossfade yo'q, easing eksponensial ease-out, bouncy yo'q.
- Kirish 0.35–0.6 s, chiqish 0.25–0.4 s. Kesishlar musiqa zarbida.
- Bir kadrda ≤ 4 so'z; UI matni ≥ 28 px.
- 5-sahnada 364 → 365 raqami ilmoq g'oyasidan; haqiqiy ilovada seriya ko'rsatkichi/olov ekrani bo'lsa shuni ishlating, aks holda ikonkadan foydalaning. Narx videoda ko'rsatilmaydi (Super 69 000 so'm/oy faqat tavsifda).
- Mualliflik huquqi bor ovoz ishlatilmaydi.
