# Shots — Voilà!: «r» nega qiyin? → Vivi bilan ovozli suhbat (18.0 s, 1080×1920, 30 fps, 540 kadr)

**Musiqa:** `apps/Salut/media/sfx/music/nightfall-future-bass-music-228100.mp3` = **100 BPM**, zarb **0.6 s** (o'lchangan, video-brain darsi). 18.0 s = 30 zarb.
Trek ofseti shunday tanlanadi: trekning kuchli zarbi (kick) t = 0.0 ga tushadi; keyin har 0.6 s da zarb.
Eslatma: umumiy topshiriqdagi «110–128 BPM» o'rniga ushbu trek 100 BPM — brief tanlagan trek va o'lchangan BPM ustun.

**Zarb to'ri (brief → zarb):** chegaralar eng yaqin zarbga surildi, jami 18.0 s qoldi.

| Chegara | Brief | Zarb (s) | Zarb № | Siljish |
|---|---|---|---|---|
| 1→2 | 1.8 | 1.8 | 3 | 0 |
| 2→3 | 4.0 | 4.2 | 7 | +0.2 |
| 3→4 | 6.2 | 6.0 | 10 | −0.2 |
| 4→5 | 8.6 | 8.4 | 14 | −0.2 |
| 5→6 | 10.8 | 10.8 | 18 | 0 |
| 6→7 | 13.0 | 13.2 | 22 | +0.2 |
| 7→8 | 15.0 | 15.0 | 25 | 0 |
| 8→9 | 16.4 | 16.2 | 27 | −0.2 |
| loop | 18.0 | 18.0 | 30 | 0 |

Sahna uzunliklari: 1.8 / 2.4 / 1.8 / 2.4 / 2.4 / 2.4 / 1.8 / 1.2 / 1.8 — hammasi 1.2–2.5 s ichida (MOTION §3).

**Morf qoidasi (hamma chegarada bir xil):** morf chegara zarbida *boshlanadi*, 0.6 s (1 zarb) davom etadi, `M.ease.outExpo` — harakatning asosiy qismi zarbning o'zida ro'y beradi, shuning uchun ko'z «urilish»ni zarbda ko'radi. Morfdan oldingi yig'ilish (bo'lsa) `M.ease.inCubic` bilan zarbga tezlashib keladi. Crossfade yo'q: har o'tishda bitta shakl keyingisiga aylanadi (r → pill, shar → to'lqin → plita, pufak → galochka, galochka → shar, plita+pufak → chiziq, matn → galochka, galochka → Vivi → logo → qidiruv maydoni).

**Doimiy qatlamlar (butun video):**
- Fon: `#0B0D24`, ustida ikkita yumshoq radial nur (binafsha `#B49CFF` 18%, pushti `#FF8FD0` 10%), markazlari `sin/cos(2π·t/18)` bo'yicha suzadi — davri aynan 18 s (loop uchun).
- Kamera: `#cam` konteyneriga `M.tf(cam,{s})`; har sahnada sekin push-in, chegarada keyingi sahna s = 1.00 dan boshlanadi (morf bilan yashiriladi). t = 0 va t = 18 da s = 1.00.
- Shriftlar: Unbounded 800–900 (sarlavha), Onest 500–700 (UI, ≥ 28 px). Oltin yo'q. Pushti faqat «r» va fransuzcha so'z urg'usi.
- Halolar: box-shadow emas, element ichida `::before` radial-gradient (video-brain darsi). Ichki chizish (shar, nur) ota shaffofligiga ko'paytiriladi.

## Kadrlar

| № | Vaqt (s) | Ekranda nima (aniq UI va matn) | Usul (MOTION §4) | Kamera | Kirish / chiqish (morf) | motion.js vositasi | Ovoz nuqtasi (peak = hodisa) |
|---|---|---|---|---|---|---|---|
| 1 | 0.0–1.8 | **S0 holati (t=0):** markazda (y 44%) shisha qidiruv maydoni 960×180, radius 40; chapda Voilà! ikonkasi 96 px (`public/icon-512.png`); placeholder Onest 500 40 px xira: «Vivi'dan so'rang…»; miltillovchi karetka; ostida 3 ta xira (40%) taklif chipi: «la rue», «rouge», «bonjour» (Onest 600 32 px). 0.3 s: placeholder yo'qoladi, kursor (pushti nurli) maydonda, matn yoziladi: **Fransuzcha «r» nega qiyin?** (Onest 700 52 px, «r» `#FF8FD0`). 1.2 s: yozish tugaydi, maydon 0.95 ga siqilib qaytadi (Enter) | 1. Kursor bilan UI | s 1.00 → 1.03, chiziqli | Kirish: S0 (loop'dan keladi). Chiqish 1.8: maydon va chiplar pastga yig'ilib yo'qoladi, matndagi pushti «r» o'sib chiqib 2-kadr sarlavhasiga aylanadi (pozitsiya+scale morfi) | `typeText(str, prog(t,0.3,0.9,linear))`, `cursorAt`, `press(t,1.2)`, `glass(.12)`, `tf` | 0.3: `typing/phone-typing-333292.mp3` (0.3–1.2, oxiri qirqiladi); 1.2: maydon bosilishi (musiqa zarbi, alohida SFX yo'q) |
| 2 | 1.8–4.2 | Ekranni to'ldiruvchi bitta **r** (Unbounded 900, balandligi ~1250 px, binafsha→pushti gradient to'ldiruv). Tomoqdan chiqqandek tebranadi: x-siljish `A·e^{−6(t−tb)}·sin(2π·7·t)`, A = 14 px, har zarbda (2.4, 3.0, 3.6) kichikroq qayta turtki. Har zarbda «r» asosidan ingichka binafsha ovoz halqasi chiqib 0.6 s da kadr chetigacha kengayadi (kadr bo'sh qolmaydi) | 5. Niqobli va kinetik matn | s 1.00 → 1.08 sekin push-in | Kirish 1.8: 1-kadrdagi «r» dan o'sadi (outExpo 0.6). Chiqish 4.2: «r» pastga siqiladi (scaleY → 0.18, radius → pill), gradienti ichida shar bo'lib qoladi, chegara shishaga aylanadi → 3-kadr pill'i | `prog`, `spring` emas (bouncy yo'q) — so'nuvchi sinus qo'lda, `tf`, `ease.inCubic` (siqilish 3.9–4.2) | 1.8: `whoosh/simple-whoosh-02-433006.mp3` peak 1.8; 4.2: shu whoosh yana peak 4.2 (siqilish) |
| 3 | 4.2–6.0 | Markazda shisha pill 680×220: chapda binafsha-pushti nur shari Ø160 ichida oq mikrofon belgisi (SVG); o'ngda **Bosing, gapiring** (Onest 700 44 px). Kursor 4.2 da pastki o'ngdan kiradi, 4.8 da sharni bosadi (shar 0.95 ga siqilib qaytadi), 4.8 va 5.4 da shardan ovoz to'lqini halqalari chiqadi, pill ostida 9 ta ustunchali jonli to'lqin (mikrofon yozmoqda) | 6. Shisha pill va nur + 1. Kursor | s 1.00 → 1.04 | Kirish 4.2: «r» dan yasaladi. Chiqish 6.0: shar kengayib gorizontal to'lqin ustunlariga yoyiladi (920 px), ustunlar bir zarbda yig'ilib so'z plitasiga aylanadi | `cursorAt`, `press(t,4.8)`, `glass(.14)`, `stagger(i,6.0,0.03)` (ustunlar), `prog` | 4.8: `click/mouse-click-290204.mp3` peak 4.8; 6.0: musiqa zarbi |
| 4 | 6.0–8.4 | Tepada (y 36%) shisha plita 760×200: **la rue** (Unbounded 900 104 px, «r» pushti) chiziq ortidan pastdan ko'tarilib chiqadi. 7.2 da pastda (y 62%) Vivi chat pufagi: chapda Vivi ikonkasi 72 px, matn «La rue — ko'cha» (Onest 600 40 px), yonida 5 ustunli «gapirmoqda» to'lqini (ovozli javob ishorasi) | 5. Niqobli matn | s 1.00 → 1.05 | Kirish 6.0: to'lqin ustunlaridan plita. Chiqish: 8.1–8.4 plita pastga sirpanib pufak ichiga yig'iladi (inCubic), 8.4 da pufak doiraga siqilib galochkaga aylanadi | `reveal(prog(t,6.0,0.6))` (niqob), `prog(t,7.2,0.45)` (pufak scale 0.9→1, outExpo), `glass` | 7.2: `pop/soft-pop-sfx-433612.mp3` peak 7.2; 8.4: musiqa zarbi |
| 5 | 8.4–10.8 | Markazda shisha doira Ø260, ichida binafsha galochka chizilib ochiladi (stroke-dashoffset 8.4–9.0); doira ichidan `::before` binafsha nur ochiladi, 8.4 va 9.6 da yumshoq to'lqin halqasi. Tepada **Vivi javob beradi** (Unbounded 800 76 px, so'zlar 0.3 s oraliqda niqobdan chiqadi). 9.6 da ostida pufak qaytadi: Vivi ikonkasi + «La rue — ko'cha» | 6. Shisha pill va nur | s 1.00 → 1.05 | Kirish 8.4: pufakdan galochka. Chiqish 10.8: galochka chizig'i qisqarib nuqtaga, doira gradient bilan to'lib mikrofon shariga aylanadi, atrofida pill qayta quriladi | `prog`, `stagger(i,8.4,0.3)`, `reveal`, `inOut` (pufak) | 8.4: `success/success-340660.mp3` peak 8.4 (3 s dan uzun bo'lsa 10.6 da qirqib so'ndiriladi) |
| 6 | 10.8–13.2 | O'rtada (y 50%) pill: shar + mikrofon belgisi. Kursor 10.8 da kiradi, 11.4 da bosadi (0.95), to'lqin halqasi. 12.0 da tepada (y 30%) plita **rouge** (Unbounded 900 104 px, «r» pushti) chiziq ortidan chiqadi. 12.6 da pastda (y 70%) Vivi pufagi: ikonka + «Rouge — qizil» + gapirmoqda to'lqini. Uch element bir-birini to'smaydi | 1. Kursor + 5. Niqobli matn | s 1.00 → 1.05 | Kirish 10.8: galochkadan shar. Chiqish 13.2: plita va pufak vertikal siqilib (scaleY → 0.02) markazdagi bitta gorizontal chiziqqa cho'ziladi (900×3 px, binafsha→pushti), pill shu chiziqqa yutiladi | `cursorAt`, `press(t,11.4)`, `reveal(prog(t,12.0,0.6))`, `prog(t,12.6,0.45)` | 11.4: `click/mouse-click-290204.mp3` peak 11.4; 12.6: `pop/pop-331049.mp3` peak 12.6 |
| 7 | 13.2–15.0 | Markazdagi chiziq ortidan so'zlar birin-ketin chiqadi (0.3 s oraliq: 13.2 / 13.5 / 13.8 / 14.1): 1-qator **Vivi bilan**, 2-qator **ovozli suhbat** (Unbounded 900 116 px; «ovozli» binafsha gradient). Chiziq o'zi ostida qoladi | 5. Niqobli va kinetik matn | s 1.00 → 1.06 sekin push-in | Kirish 13.2: chiziq — 6-kadrdan. Chiqish: 14.7–15.0 matn gorizontal siqilib (scaleX → 0) markaz nuqtasiga yig'iladi (inCubic), 15.0 da nuqtadan galochka chiziladi | `reveal`, `stagger(i,13.2,0.3)`, `ease.inCubic`, `tf` | 13.2: `whoosh/swoosh-010-352856.mp3` peak 13.2 |
| 8 | 15.0–16.2 | Shisha doira Ø300 ichida galochka (15.0–15.3 chiziladi); 15.6 da galochka markazidan doiraviy niqob kengayib Vivi yuzini ochadi (`public/icon-512.png`, 480 px), atrofida binafsha `::before` nur | 8. Logo morfi | s 1.00 → 1.04 | Kirish 15.0: matn nuqtasidan galochka. Chiqish 16.2: Vivi ikonkasi 480 → 260 px kichrayib tepaga (y 38%) siljiydi, ostidan so'z belgisi chiqadi → logo kartasi | `prog`, clip-path `circle()` niqob `prog(t,15.6,0.6)`, `tf` | 15.6: `pop/pop-402324.mp3` peak 15.6 |
| 9 | 16.2–18.0 | **16.2–17.4 logo kartasi:** Voilà! ikonkasi 260 px; **Voilà!** (Unbounded 900 120 px) chiziq ortidan chiqadi; ostida «Gapirib o'rganing» (Onest 600 44 px); havola «voila-fr.up.railway.app» (Onest 500 34 px, binafsha). **17.4–18.0 loop o'rami:** ikonka 260 → 96 px bo'lib qidiruv maydoni chap uyasiga uchadi; «Voilà!» va ikki qator maydon shisha to'rtburchagiga (960×180) yig'iladi; maydonda placeholder «Vivi'dan so'rang…», ostida 3 chip — t = 18.0 da aynan S0 | 8. Logo morfi | 16.2–17.4: s 1.00 → 1.03; 17.4–18.0: s 1.03 → 1.00 (outExpo) | Kirish 16.2: Vivi'dan logo. Chiqish 18.0 = 1-kadr t = 0 (S0) | `reveal`, `prog(t,17.4,0.6)`, `tf`, `glass(.12)` | 16.2: `success/sfx-acceptation-363730.mp3` peak 16.2, 17.9 gacha so'ndiriladi; 17.4: `whoosh/simple-whoosh-382724.mp3` peak 17.4 |

**So'zlar nazorati:** sarlavhalar — 4 / 1 / 2 / 2 / 3 / 1 / 4 / 0 / 1 (+qator va havola). Pufak va chiplar — UI matni (izohli: «La rue — ko'cha»). Hech bir karta/pill/doira bo'sh emas: har birida so'z, ikonka yoki mikrofon/galochka bor. Matn boshqa element ortida qolmaydi (6-kadrda plita / pill / pufak alohida qatorlarda).
**Faktlar:** faqat Vivi so'zga ovozli javob beradi; «talaffuzni baholaydi», «bepul», narx, «24/7» ekranda yo'q.

## Loop: t = 18.0 ≡ t = 0 piksel-piksel

1. **Bitta holat, bitta funksiya.** S0 (qidiruv maydoni + ikonka + placeholder + 3 chip, kamera s = 1.00, karetka ko'rinadi) bitta `const S0` obyekti va bitta `drawSearch(S0)` funksiyasi bilan chiziladi; 1-kadr (0–0.3 s) ham, 9-kadr o'rami oxiri ham aynan shu funksiyani chaqiradi — nusxa emas.
2. **Vaqt modul bilan.** `window.seek = (t) => render(((t % 18) + 18) % 18)` — shuning uchun `seek(18)` matematik jihatdan `seek(0)` bilan bir xil.
3. **Barcha davriy harakatlar 18 s ga bo'linadi:** fon nuri `2π·t/18`; karetka miltillashi davri 0.6 s (18/0.6 = 30), t = 0 da «yoniq» fazasi; tebranish va halqalar 17.4 gacha to'liq so'nadi (oxirgi halqa 9.6 da, oxirgi tebranish 3.6 da).
4. **Tasodif va soat yo'q:** `Math.random`, `Date.now`, `performance.now`, CSS animation/transition, `<video>` ishlatilmaydi; hamma narsa faqat `t` dan.
5. **Morf aniq tugaydi:** o'ram `M.prog(t,17.4,0.6,M.ease.outExpo)`; `outExpo(1) === 1` (kodda `p >= 1 ? 1`), demak t = 18.0 da qiymatlar S0 ga aniq teng, qoldiq 0.001 yo'q.
6. **Render:** 540 kadr, i = 0…539, t = i/30. t = 18.0 kadri render qilinmaydi (u 0-kadrning dublikati bo'lardi va loop'da qotib qolish beradi).
7. **Tekshiruv (build'dan keyin):** `seek(0)` va `seek(18)` skrinshotlari solishtiriladi — `compare -metric AE a.png b.png null:` natijasi **0** bo'lishi shart; qo'shimcha 539-kadr → 0-kadr farqi ko'z bilan uzluksiz (o'ram 17.967 da ~99.9%).
8. **Ovoz chocki:** musiqa 0.0–18.0 qirqiladi, t = 0 kick'ga tushadi; chokda 20 ms mikro-fade (chiqish) qo'yiladi; hech bir SFX dumi 18.0 dan oshmaydi (acceptation 17.9 gacha so'ndiriladi).

## Nazoratchi uchun preview vaqtlari
Preview kadrlari t = 0.15 + i·17.7/11: 0.15 (S0, yozish boshlanmagan), 1.76 (savol tayyor), 3.37 («r» tebranishi), 4.98 (bosishdan keyin to'lqin), 6.59 («la rue» chiqmoqda), 8.20 (**pufakka yig'ilish o'rtasi — xato emas**), 9.81 (galochka + pufak), 11.41 (rouge pill bosildi), 13.02 (rouge + pufak), 14.63 (matn to'liq), 16.24 (**Vivi → logo morfi boshida — xato emas**), 17.85 (**loop o'rami o'rtasi, maydonga yig'ilmoqda — yakun kartasi emas**).
