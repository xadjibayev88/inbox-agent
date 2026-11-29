# Brief — 20261129-gotopic-3 (Go Topic, 18 s, 9:16)

**Manba:** ref-9 (hisoblagichli katta matn, sarlavha atrofida halqa) | hook #12 «aniq raqam» | prompt U13 (bitta timeline, kursor vaqtlari, label'lar).

**Faktlar:**
- «24 harf: 10 unli + 14 undosh», «undosh + unli = bo'g'in: ㄴ + ㅏ = 나, ㅁ + ㅜ = 무» — `apps/gotopic/src/data/course.ts` («Hangul — 24 harf», «Undosh + unli = bo'g'in»).
- «30 000 so'zlik lug'at» — brand.md va README.md.
- Hori «o'qiy oldingiz!» — maskot reaksiyasi (hazil/ruh), alohida ilova funksiyasi va'dasi emas; ekranda «Super» belgisi yo'q, chunki AI suhbat ko'rsatilmaydi.
- Narx yo'q. Raqib nomi yo'q. Palitra bitta: ilova palitrasi (`#0B0D24`, `#B49CFF`, `#FF8FD0`, oltin `#FFD23F` faqat sanagich yakuni uchun emas — XP yo'q, ishlatilmaydi). Shriftlar: Unbounded, Onest, Noto Sans KR. Sakrovchi easing yo'q.

**Hook:** «24 ta harf» (hooks.md, 19/20). Sanash qoidasi: o'qiladigan so'z + koreyscha belgi + raqam ≤ 4; fondagi xira dekor Hangul sanalmaydi; hisoblagich raqami so'z sifatida sanaladi.

SFX yo'li: `apps/gotopic/media/sfx/`; butun video ostida `music/nightfall-future-bass-music-228100.mp3` (past).

## Sahnalar

| # | Vaqt (s) | Nima ko'rinadi | MOTION usuli | Ekrandagi so'zlar | O'tish | Ovoz |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.4 | ILMOQ. Qorong'i fon, ulkan raqam 0 dan 24 gacha sanaydi, 24 da pushti urg'u bilan qotadi. | Niqobli va kinetik matn | 24, ta harf (3) | Raqam siqilib sarlavhaga aylanadi | `scifi/shine-6-268910.mp3` |
| 2 | 1.4–3.4 | Sarlavha «Hangul» markazda; harflar ㄱ ㄴ ㅁ ㅏ ㅣ ㅜ sarlavha atrofida halqa bo'lib aylanadi (24 ta, 3D perspektiva). | Sarlavha atrofidagi halqa | Hangul (1) | Halqa markazga tortiladi | `whoosh/swoosh-06-351021.mp3` |
| 3 | 3.4–5.2 | Halqa ikkiga bo'linib yig'iladi: 14 undosh chapda, 10 unli o'ngda, sonlar sanaladi. Tepada bo'lim paneli: Harf → Bo'g'in → So'z. | Sarlavha atrofidagi halqa + Bo'lim paneli | 14 undosh, 10 unli (4) | Undosh ㄴ kattalashadi | `pop/soft-pop-sfx-433612.mp3` |
| 4 | 5.2–7.0 | Shisha karta ichida bo'sh «quti». Kursor ㄴ ni bosadi (0.95 ga kichrayadi), harf qutiga uchib kiradi. | Kursor bilan UI | ㄴ (1) | Quti o'ngga suriladi | `click/ui-sound-374228.mp3` |
| 5 | 7.0–8.8 | Kursor ㅏ ni bosadi, qutida ㄴ + ㅏ = 나 birlashadi (nur). | Kursor bilan UI + Niqobli va kinetik matn | ㄴ, ㅏ, 나 (3) | 나 kattalashib kadrni to'ldiradi | `click/ui-sound-374228.mp3`, `success/success-340660.mp3` |
| 6 | 8.8–10.6 | Ikkinchi bo'g'in: ㅁ + ㅜ = 무 (shu tezlikda, kursor yo'li qisqa). | Kursor bilan UI | ㅁ, ㅜ, 무 (3) | Bo'g'in yuqoriga uchadi, Hori chiqadi | `click/ui-sound-374228.mp3`, `pop/soft-pop-sfx-433612.mp3` |
| 7 | 10.6–12.2 | Oq yo'lbars Hori bo'g'inlar yonida quvonadi; pufakda «O'qiy oldingiz!». | Niqobli va kinetik matn | O'qiy oldingiz! (2) | Pufak karta ichiga morf | `success/sfx-acceptation-363730.mp3` |
| 8 | 12.2–14.0 | Kamera lug'at kartasiga zoom qiladi (liquid glass karta, so'zlar ro'yxati). Kursor so'zni belgilaydi. | Kursor bilan UI + Faol nuqtali ro'yxat | Lug'at (1) | Karta ekranga o'sadi | `whoosh/swoosh-014-383768.mp3` |
| 9 | 14.0–16.5 | ISBOT. Hisoblagich 0 dan 30 000 gacha sanaydi. | Niqobli va kinetik matn + Shisha pill va nur | 30 000 so'z (2) | Raqam shisha sharga siqiladi | `scifi/shine-6-268910.mp3` |
| 10 | 16.5–18.0 | LOGO KARTASI (`#0B0D24`). Hori/shar Go Topic logosiga morf bo'ladi (public/icon.svg), ostida bir qator va havola. Oxirgi kadr 1-kadr raqamiga ulanadi. | Logo morfi | Hangul bepul darslarda, gotopic.up.railway.app (4) | Loop | `success/game-start-317318.mp3` |

## Tekshiruv ro'yxati
- Jami 18.0 s (1.4+2.0+1.8+1.8+1.8+1.8+1.6+1.8+2.5+1.5); har sahna 1.2–2.5 s; logo 1.5 s; birinchi 1 s da ilmoq.
- MOTION usullari: 6 xil (Niqobli va kinetik matn, Sarlavha atrofidagi halqa, Bo'lim paneli, Kursor bilan UI, Faol nuqtali ro'yxat, Shisha pill va nur, Logo morfi — jami 7).
- Ekranda ≤ 4 so'z; «bepul» faqat darslarga bog'langan.
