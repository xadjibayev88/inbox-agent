# Brief — 20261129-s0819-gotopic-2 (Go Topic, 17 s, 9:16)

**Manba:** trend B.13 («Zoom in» interaktiv) | hook #4 (Go Topic) | prompt U13 (kursor yo'li, label'lar, bosish = kichrayish) | ref-8 (almashinuvchi faol ro'yxat) | ref-11 (zarbma-zarb so'zlar).

**Koreyscha manba:** `apps/gotopic/src/data/topik.ts`, `GRAMMAR` massivi. Matnlar o'sha fayldan aynan olingan.
- 1-savol (11-qator): `q` «저___ 학생이에요.», variantlar 는 / 은 / 를 / 에, to'g'ri «는». Izoh: «Mavzu qo'shimchasi: unlidan keyin «는», undoshdan keyin «은».»
- 2-savol (23-qator): `q` «선생님___ 한국 사람이에요.», variantlar 은 / 는 / 를 / 에서, to'g'ri «은». Izoh: «"선생님" undosh bilan tugaydi, shuning uchun «은».»
- 3-savol (59-qator): `q` «저는 커피___ 좋아해요.», variantlar 를 / 을 / 은 / 에서, to'g'ri «를». Izoh: «"커피" unli bilan tugaydi, shuning uchun «를».»
- Ekrandagi izohlar shu izohlarning qisqartmasi (ma'no o'zgarmagan).
- Faktlar: «96 grammatika savoli, 10 kategoriya» — apps/gotopic/README.md, 14-qator. topik.ts sarlavhasi: rasmiy TOPIK savollari emas, mualliflik mashqlari, shuning uchun ekranda «TOPIK uslubidagi» deyiladi.

**Hook:** «Qaysi biri to'g'ri?» (hooks.md, 19/20). Va'da videoda bajariladi: 3 ta savol, har biriga izoh.

**Sanash qoidasi:** bir kadrdagi o'qiladigan so'z va koreyscha so'z/belgi birga ≤ 4. «___» va «1/3» tipidagi sanagich: sanagich so'z sifatida sanalgan. Fondagi xira, o'qib bo'lmaydigan dekor Hangul (ㅇ ㅁ ㅅ shakllari) sanalmaydi. Ranglar, shriftlar, vaqt MOTION.md dan (Unbounded, Onest, Noto Sans KR; qorong'i `#0B0D24`, binafsha `#B49CFF`, pushti `#FF8FD0`). Palitra bitta: ilova palitrasi. Sakrovchi easing yo'q.

## Sahnalar

SFX yo'li: `apps/gotopic/media/sfx/` ostida.

| # | Vaqt (s) | Nima ko'rinadi | MOTION usuli | Ekrandagi so'zlar | O'tish | Ovoz |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.2 | ILMOQ. Qorong'i fon, juda mayda xira 은 · 는 shakllari, kamera tez zoom qiladi, u savol kartasiga aylanadi. «to'g'ri» pushti urg'u. | Niqobli va kinetik matn + sekin zoom | Qaysi biri to'g'ri? (3) | Kamera karta ichiga kiradi | `whoosh/swoosh-06-351021.mp3`; butun video ostida `music/nightfall-future-bass-music-228100.mp3` (past) |
| 2 | 1.2–2.5 | 1-savol kartasi (shisha panel). Kursor kirib keladi. Tepada bo'lim paneli: sanagich 1/3. | Bo'lim paneli + Kursor bilan UI | 1/3, 저___, 학생이에요. (3) | Karta yuqoriga suriladi, variantlar pastdan chiqadi (niqob) | `pop/soft-pop-sfx-433612.mp3` |
| 3 | 2.5–3.8 | 4 variant: 는 / 은 / 를 / 에, faol nuqta sakraydi. Kursor 은 ni bosadi (0.95 ga kichrayadi), xato: qizil nur, variant gorizontal silkinadi. | Faol nuqtali ro'yxat + Kursor bilan UI | 는, 은, 를, 에 (4) | Nuqta 는 ga sakraydi | `click/ui-sound-374228.mp3`, `error/sfx-erreur-363728.mp3` |
| 4 | 3.8–5.4 | Kursor 는 ni bosadi, u yonadi (binafsha-pushti nur), bo'sh joyga uchib kiradi, so'ng savol kartasi xiralashib o'qib bo'lmaydigan fonga o'tadi (matni sanalmaydi). Izoh ketma-ket (bir vaqtda bitta qator): avval unli, so'ng undosh. | Kursor bilan UI + Niqobli va kinetik matn | «Unlidan keyin 는», keyin «Undoshdan keyin 은» (har vaqtda 3) | So'z chiziq ortidan chiqadi/ketadi | `click/ui-sound-374228.mp3`, `success/success-340660.mp3` |
| 5 | 5.4–6.7 | 2-savol. Sanagich 2/3. Karta zarb bilan keladi, kursor yo'l oladi. | Bo'lim paneli + Kursor bilan UI | 2/3, 선생님___, 한국, 사람이에요. (4) | Izoh matni karta ichiga morf | `whoosh/swoosh-014-383768.mp3` |
| 6 | 6.7–8.0 | Variantlar: 은 / 는 / 를 / 에서. Kursor 은 ni bosadi, to'g'ri nur (alohida belgi yo'q). | Faol nuqtali ro'yxat + Kursor bilan UI | 은, 는, 를, 에서 (4) | Nuqta sakrashi | `click/ui-sound-374228.mp3`, `pop/soft-pop-sfx-433612.mp3` |
| 7 | 8.0–9.2 | Izoh: «선생님» belgilanadi, ostiga chiziq, strelka 은 ga. | Niqobli va kinetik matn | 선생님, undosh, 은 (3) | Harflar bo'linib keyingi kartaga uchadi | `typing/text-sound-4-30218.mp3` |
| 8 | 9.2–10.5 | 3-savol. Sanagich 3/3. Kursor kirib keladi. | Bo'lim paneli + Kursor bilan UI | 3/3, 저는, 커피___, 좋아해요. (4) | Karta pastga tushadi, variantlar chiqadi | `whoosh/swoosh-014-383768.mp3` |
| 9 | 10.5–11.8 | Variantlar: 를 / 을 / 은 / 에서. Kursor 를 ni bosadi, to'g'ri nur. | Faol nuqtali ro'yxat + Kursor bilan UI | 를, 을, 은, 에서 (4) | Nuqta sakrashi | `click/ui-sound-374228.mp3`, `success/success-340660.mp3` |
| 10 | 11.8–13.2 | Izoh: «커피» unli bilan tugaydi, strelka 를 ga. Sanagich 3/3 to'lib yonadi. | Niqobli va kinetik matn + Shisha pill va nur | 커피, unli, 를, 3/3 (4) | Matn shisha pill ichiga yig'iladi | `typing/text-sound-4-30218.mp3`, `pop/soft-pop-sfx-433612.mp3` |
| 11 | 13.2–15.5 | ISBOT. Shisha pill kengayadi, ichida raqamlar sanaladi (0 dan 96 va 10 gacha). | Shisha pill va nur + Niqobli va kinetik matn | 96 savol, 10 kategoriya (4) | Pill siqilib sharga aylanadi | `scifi/shine-6-268910.mp3` |
| 12 | 15.5–17.0 | LOGO KARTASI (`#0B0D24`). Shar Go Topic logosiga morf bo'ladi (public/icon.svg), ostida bir qator va havola. | Logo morfi | TOPIK uslubidagi mashqlar, gotopic.up.railway.app (4) | Oxirgi kadr 1-kadr zoomiga ulanadi (loop) | `success/game-start-317318.mp3` |

## Tekshiruv ro'yxati
- Jami 17.0 s; har sahna 1.2–2.5 s (eng uzuni 11-sahna 2.3 s); logo 1.5 s.
- MOTION usullari: 6 xil (Kursor bilan UI, Niqobli va kinetik matn, Faol nuqtali ro'yxat, Shisha pill va nur, Bo'lim paneli, Logo morfi).
- Narx yozilmagan. «Bepul» faqat darslarga (tavsifda). Raqib nomi yo'q. Rasmiy TOPIK savoli deb aytilmaydi.
- Ekranda «harf» deb yozilmaydi (은/는 qo'shimcha).

Tahrir: (1) 4-sahna: savol kartasi izohdan oldin xiralashadi, shunda kadrda ≤ 4 so'z; (2) 6-sahnadan «✓» olindi (variantlar bilan 5 belgi bo'lardi); 10-sahnada «3/3» sanagichi hisobga olindi (4); (3) tavsifga #hangul #uzbekistan qo'shildi (xeshteg 5 → 7, script-brain: 6–10). Vaqt (17.0 s), usullar (6 xil), koreyscha matn (GRAMMAR) va 96/10 faktlar tekshirildi, to'g'ri.
