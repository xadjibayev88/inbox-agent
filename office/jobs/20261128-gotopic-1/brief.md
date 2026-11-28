# Brief — 20261128-gotopic-1 (Go Topic, 20 s, 9:16, loop)

Funksiya: Hangul'dan TOPIK 6 gacha yo'l va 30 000 so'zlik lug'at.
Namuna g'oya: prompt-library `demonugc-4c5753` (Morphing UI states loop) — bitta shisha shakl uzilmay holatdan holatga morf bo'ladi (pill, halqa, ustun, telefon, karta, hisoblagich, logo), oxirgi kadr = birinchi kadr. Ritm 120 BPM (zarb = 0.5 s), kesishlar zarbda. Qora-oq o'rniga ilova palitrasi.
Reference: `ref-11` — zarbma-zarb katta so'zlar, hisoblagich, kursor bilan UI, nuqtalar to'ri shakl o'zgartiradi.
Palitra (faqat tungi, ilova palitrasi, boshqasi aralashmaydi): fon `#0B0D24`, kartalar `#12153A`, binafsha `#B49CFF`/`#7B5CF0`, pushti `#FF8FD0`/`#E0479E` (bitta urg'u), oltin `#FFD23F` (faqat XP), matn `#EEF0FF`. Shriftlar: Unbounded, Onest, Noto Sans KR (Hangul).
Musiqa: `music/nightfall-future-bass-music-228100.mp3` fonda (past ovozda), kesishlar zarbga tushadi.

## Ilmoq (0.0–1.0 s)
Qorong'i fon, markazda shisha pill va yonib turgan pushti kursor. Kursor kirib, 0.1 s dan «안녕하세요» ni tez yozadi (Noto Sans KR 900, katta). 1.0 s gacha so'z to'liq yozilgan.

## Sahnalar
Bitta shisha shakl hamma sahnada yashaydi; har o'tish — shu shaklning morfi (crossfade yo'q).

| # | Vaqt (s) | Nima ko'rinadi | MOTION.md usuli | Ekrandagi so'z (≤4) | O'tish | Ovoz (sfx/) |
|---|---|---|---|---|---|---|
| 1 | 0.0–1.5 | Shisha pill, kursor «안녕하세요» yozadi, Enter bosiladi (tugma 0.95 ga siqiladi). Pastda bo'lim paneli: 4 ta nuqta, faqat faol bo'lim nomi yoziladi (Hangul · TOPIK · Lug'at · Hori; birinchisi faol) | 1 Kursor bilan UI; 7 Bo'lim paneli | 안녕하세요 | Enter urilishi: pill harflarga yorilib 3-sahnaga tomon cho'ziladi | typing/keyboard-typing-fast-371229.mp3; click/mouse-click-290204.mp3 (1.0 s) |
| 2 | 1.5–3.5 | Hangul bo'g'inlari ㅇ ㅁ ㅅ ga bo'linadi, uchta pushti-binafsha shakl markazga uchib kiradi; sarlavha niqob ortidan chiqadi | 5 Niqobli va kinetik matn | Hangul | Shakllar halqaga yig'iladi (morf) | whoosh/swoosh-015-383769.mp3 (1.5 s); pop/pop-402324.mp3 (2.5 s) |
| 3 | 3.5–5.5 | ㅇ ㅁ ㅅ sarlavha atrofida halqa bo'lib aylanadi, markazda sarlavha, sekin push-in | 3 Sarlavha atrofidagi halqa; 5 Kinetik matn | Koreys tili / o'yin kabi | Halqa uzilib, shakllar pastga tushib ustun asoslariga aylanadi | scifi/shine-6-268910.mp3 (3.5 s); whoosh/simple-whoosh-382724.mp3 (5.3 s) |
| 4 | 5.5–7.5 | Shakllar 3D ustunlarga o'sadi, kamera ular orasidan o'tadi; TOPIK 1 → 6, raqam sanaladi, oltin emas — pushti-binafsha gradient | 2 3D perspektiva; 7 Bo'lim paneli (TOPIK faol) | TOPIK 1 → 6 | Eng baland ustun (6) telefon ramkasiga yig'iladi | pop/marimba-bloop-2-188149.mp3 (zarbma-zarb, 5.5/6.0/6.5 s); whoosh/swoosh-014-383768.mp3 (7.3 s) |
| 5 | 7.5–9.0 | Telefon ekrani 20° egilib suzadi; ichida so'zlar ro'yxati, faol so'z to'q, qolganlari xira, nuqta sakraydi | 2 3D suzuvchi ekran; 4 Faol nuqtali ro'yxat | Lug'at | Kamera faol so'zga kiradi | click/ui-sound-374228.mp3 (nuqta sakrashi, 8.0 s); whoosh/woosh-230554.mp3 (8.8 s) |
| 6 | 9.0–11.0 | Kursor «안녕하세요» so'zini bosadi (0.95 siqilish), lug'at kartasi ochiladi: «Salom», +10 XP oltin sanaladi | 1 Kursor bilan UI; 6 Shisha pill | +10 XP | Karta kichrayib XP-pillga morf bo'ladi | click/confirm-tap-394001.mp3 (9.3 s); notify/happy-message-ping-351298.mp3 (10.0 s) |
| 7 | 11.0–12.5 | XP pill yuqoriga uchib, hisoblagich halqasiga aylanadi; ichida 0 | 3 Halqa; 7 Bo'lim paneli (Lug'at faol) | 0 | Halqa kadrni to'ldiradi (O harfi doiraga aylanib yutadi, ref-11) | whoosh/whoosh-velocity-383019.mp3 (11.0 s); scifi/sci-fi-sfx-1-350830.mp3 (12.0 s riser) |
| 8 | 12.5–14.5 | Hisoblagich 0 → 30 000, so'zlar (Hangul) zarbma-zarb yonib-o'chadi, oxirida katta raqam urilib to'xtaydi, pushti nur | 5 Kinetik matn; 6 Shisha va nur | 30 000 so'z | Raqam bo'linib, nuqtalar to'ri bo'ladi | pop/pop-331049.mp3 (har zarb 12.5/13.0/13.5/14.0 s); success/success-340660.mp3 (14.0 s) |
| 9 | 14.5–16.0 | Nuqtalar to'ri «Bepul darslar» yozuviga yig'iladi, shisha pill ichida | 5 Niqobli matn; 6 Shisha pill | Darslar bepul | Pill kengayib karta bo'ladi | whoosh/swoosh-2-359826.mp3 (14.5 s); click/ui-sound-270349.mp3 (15.2 s) |
| 10 | 16.0–18.5 | Karta to'liq ekranga o'sadi: Hori AI ustoz (yo'lbars) chiqadi, bo'lim paneli «Hori» faol, so'ng Hori shisha sharga aylanib logoga morf bo'ladi | 8 Logo morfi; 7 Bo'lim paneli | Hori AI ustoz | Shar logo kartasiga aylanadi | pop/bubble-pops-272427.mp3 (16.5 s); notify/bright-notification-352449.mp3 (17.0 s); scifi/shine-6-268910.mp3 (18.2 s) |
| 11 | 18.5–20.0 | Logo kartasi (`public/icon.svg`), ostida «gotopic.up.railway.app» va «@gotopic.uz». 18.5–19.75 s toza kadr; 19.75–20.0 s logo kichrayib birinchi kadrdagi shisha pill + kursorga qaytadi | 8 Logo morfi; loop | gotopic.up.railway.app | Loop: oxirgi kadr = birinchi kadr | pop/soft-pop-sfx-433612.mp3 (18.6 s); whoosh/whoosh-end-384629.mp3 (19.75 s) |

Jami: 1.5+2+2+2+1.5+2+1.5+2+1.5+2.5+1.5 = 20.0 s. Har sahna 1.2–2.5 s; logo kartasi 1.5 s (shundan 1.25 s havola toza ko'rinadi).

Qoida: bo'lim panelida bir vaqtda faqat faol nom matn bo'ladi, qolganlari nuqta — kadrda ≤ 4 so'z saqlanadi.

## Usullar (MOTION.md raqami bilan): 1, 2, 3, 4, 5, 6, 7, 8 — hammasi ishlatilgan (talab: kamida 3).

## Loop
Birinchi kadr: `#0B0D24` fon, markazda shisha pill va yonayotgan pushti kursor (matn hali yo'q). 11-sahnaning 19.75–20.0 s da logo shu pillga qaytadi; 0.0 s kadr bilan bir xil.

## Faktlar (faqat brand.md)
Darslar bepul; Super 69 000 so'm/oy (videoda emas, tavsifda); 30 000 so'zlik lug'at; TOPIK mashqlari; Hori AI ustoz; Hangul → TOPIK 6; havola https://gotopic.up.railway.app; @gotopic.uz. «Salom» = 안녕하세요 tarjimasi. To'qima raqam yo'q (+10 XP — topshiriqdagi funksiya).

## Eslatma motion-dizaynerga
- apps/gotopic/media/instagram/INSTAGRAM.md mavjud emas; faktlar brand.md dan.
- Easing: eksponensial ease-out, sakrovchi yo'q; kirish 0.35–0.6 s, chiqish 0.25–0.4 s; hech narsa 0.5 s dan ortiq qotmaydi (sekin push-in/suzish).
- Hangul: Noto Sans KR 700–900; UI matni ≥ 28 px (1080 kenglikda); bir kadrda ≤ 4 so'z.
- Tashqi ref kadrlar videoga qo'shilmaydi, faqat g'oya.
