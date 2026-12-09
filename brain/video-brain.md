# Video miyasi (2-menejer jamoasi o'qiydi va to'ldiradi)

Har video oldidan to'liq o'qiladi. Har video tugagach 2-menejer «Darslar» bo'limiga 1–3 ta yangi dars qo'shadi
(takrorini emas, eskirganini almashtirib). Fayl ≤ 120 qator.

## Ishlab chiqarish qoidalari (tasdiqlangan)
- Sahna faqat `window.seek(t)` dan hisoblanadi; `office/lib/motion.js` dagi vositalardan foydalan (prujina, easing, kursor, yozish, niqob, shisha).
- Har sahnada kamida bitta ko'rinadigan harakat; 0.5 s dan ortiq qotib turmaydi (sekin push-in yoki suzish).
- Ilova ikonkasi va haqiqiy funksiya nomlari ekranda bo'lsin (`apps/<repo>/public/icon-512.png`).
- Loop video bo'lsa — oxirgi kadr birinchisiga piksel-piksel teng.
- Ovoz: kesish va urilishlar musiqa zarbiga (BPM dan hisobla); whoosh — o'tish, click/pop — bosish, success — natija.

## Taqiqlar (sifat nazoratidan o'rganilgan)
- Ichi bo'sh telefon/karta/shisha panel — doim ichiga haqiqiy UI (so'z, tugma, raqam) qo'y. (2026-11-28, Go Topic)
- Matn boshqa element ortida qolmasin; sarlavha va kartani bir vaqtda bir joyga qo'yma. (2026-11-28, «Hori» yozuvi)
- Izohsiz yozuv yo'q («2 → 6» emas, «TOPIK 2 → 6»).
- Kadrning > 60% bo'sh fon / faqat rangli dog' bo'lmasin.
- Bir kadrda ≤ 4 so'z sarlavha (brief nima desa o'sha).

## Yaxshi ishlagan usullar
- Voilà: bildirishnoma → ikonka ekranni to'ldiradi → dars → so'z plitalari javobga uchadi → olov raqami (ref-14) — egasiga yoqadigan tuzilma.
- Kursor bilan bosish (tugma 0.95 ga siqilib qaytadi) va matn yozilishi — har videoda ishonchli ishlaydi.
- Bitta shisha shakl sahnadan sahnaga morf bo'lib o'tishi — o'tishlarni bog'laydi.

## Darslar
- 20261129: SFX vaqtini fayl boshi emas, eng baland nuqtasi (peak) hodisaga tushadigan qilib qo'y; 3 s dan uzun success/whoosh keyingi sahnaga oshib ketadi.
- 20261129: 20261129: Shaffofligi 0 ga tushgan elementning backdrop-filter blur'i so'nmaydi va «arvoh» to'rtburchak qoladi — blur radiusini ham kirish progressiga ko'paytir.
- 20261129: 20261129: Preview 12 kadri (qadam ≈1.61 s) yakuniy logo kartasini (16.8–17.7) o'tkazib yuboradi — nazoratdan oldin final renderdan logo kartasi kadrini (masalan 17.15) alohida chiqarib ko'r.
- 20261129: 20261129: Shar→logo morfida shar 0.4 s davomida ≥700 px bo'lib tursin va yakun matni morf bilan birga chiqsin, aks holda o'tish kadri >60% bo'sh fon bo'ladi.
- 20261129: Kursor bosishidan chiqadigan ovoz halqasi shisha pill orqali ko'rinib, matnni kesadi: ring() ga matn/pill to'rtburchaklarini evenodd clip bilan kesib tashlash parametrini ber.
- 20261129: Chat sahnasida javob pufagi kech chiqsa kadrning pastki yarmi bo'sh qoladi: pufak skeletini (ikonka + «gapirmoqda» ustunchalari) oldindan qo'y, matnni zarbda yoz; oldingi javobni tepada chat tarixi qilib qoldir.
- 20261129: office/mix.py SFX ni qirqmaydi va fade bermaydi: uzun fayllar (typing 24 s, success 3 s) kerakli joydan oshib ketadi — qisqa fayl tanla yoki mix.py ga trim qo'shilsin.
- 20261201: 20261201: trek boshi kicksiz ambient bo'lishi mumkin — kadr-rejissyoridan oldin drop vaqtini o'lchab, cues.json ga `music_ss` yoz (mix.py endi qo'llaydi).
- 20261201: 20261201: «arvoh kvadrat» sababi blur emas, fondagi deko Hangul harfi (ㅁ) bo'lishi mumkin — avval deko elementlarni tekshir.
- 20261201: 20261201: ro'yxat sahnasida bandlarni boshidan katta (balandlik ≥130, shrift ≥60) va vertikal markazda qo'y — aks holda 3 tekshiruvda ham «bo'sh fon» chiqadi.
- **HyperFrames** (`hyperframes`, `hyperframes-registry` ~450 tayyor blok: o'tishlar, kinetik matn, sarlavhalar, grafiklar, 3D) — HTML'dan video. Yangi motion reel uchun birinchi tanlov. CLI: `npm i -g hyperframes@0.10.11`; render: `PRODUCER_HEADLESS_SHELL_PATH=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell DO_NOT_TRACK=1 hyperframes render -q looks -w 4 -o out.mp4` (portret: `init --resolution portrait`). Mavjud Remotion ishini ko'chirish: `remotion-to-hyperframes`.
- **Remotion** (`remotion-*` rasmiy skill'lar) — mavjud `/tmp/claude-0/rem` loyihasi, karaoke titrlar (`remotion-captions`), tayyor Elements.
- **Claude Video** (`video`, `video-edit`, `video-audio`, `video-caption`, `video-export`, `video-analyze`...) — FFmpeg ishlari: kesish, ovoz LUFS, titr, platforma eksporti.
- **Claude Shorts** (`claude-shorts`, `video-shorts`) — uzun videodan qisqa kliplar. Python: `/root/.shorts-skill` (faster-whisper CPU, mediapipe, opencv).
- **Motion Skills** (iart: `short-form-video`, `caption-animation`, `explainer-video`, `chart-animation`, `animated-infographic`, `countdown-video`, `ad-creative-video`, `ad-launch-video`...; Charlie Hills: `motion-effects`, `title-sequence-3d`, `vox-explainer`...).
- TAQIQ: pullik API'li qismlar (`video-generate` Veo/Runway, `video-image` Gemini/OpenAI, HeyGen avatar/TTS) ishlatilmaydi — pul sarflanmaydi. Ovoz har doim ElevenLabs "Qo'qonlik smmchi Yusufxon". MOTION.md avval o'qiladi.
- 20261207: 20261207: 3D kartalar kirish bosqichida preview kadrida «bo'sh fon» bo'lib ko'rinadi: nazoratchiga sahna o'rtasidagi (11.6 s) kadrni alohida ber yoki kirishni 0.4 s ga qisqartir.
- 20261207: 20261207: Ketma-ket ikki matn sahnasida chiqish/kirish oynalari kesishsa matnlar ustma-ust tushadi: oldingisi tugagach keyingisini och.
- 20261207: 20261207: Sanagich oraliq raqami («29 880») preview'da qoladi: sanashni sahna oxiridan ≥0.4 s oldin tugat; loop uchun fon nuri davrini video uzunligiga teng qil (sin(2πt/T)).
- 20261208: 20261208: Preview qadami (dur−0.3)/11 = 1.79 s (20 s videoda), 1.6455 emas: nazoratchiga kadr vaqtlarini shu formula bilan ber, aks holda u sahnalarni noto'g'ri (masalan «Hori sahnasi yo'q») deb topadi.
- 20261208: 20261208: Kengligi 1080 ga yaqin Unbounded sarlavha (≥130 px, 13 harf) chetdan chiqib ketadi — 112 px dan oshirma; halqa plitalari markazdagi yozuv ustidan o'tmasin (radiusni doimiy tut).
- 20261208: 20261208: Loop: xira Hangul «arvoh» matni 0 s va oxirida bir xil, logo/nom esa 19.4 s da so'nsin — shunda 0 s va 19.97 s kadrlari mos tushadi.
- 20261210: 20261210: Zodiak belgilari (♈) Chromium'da rangli emoji bo'lib chiqadi — DejaVu Sans + U+FE0E (matn varianti) ber; 12 elementli ro'yxat o'rniga 3×4 to'r ishlat va nomni faqat faol plitkada ko'rsat (kadrda ≤4 so'z).
- 20261210: 20261210: 3D karta aylanishi nuqta sakrashidan kech qolsa faol plitka va karta mos kelmaydi — aylanish ≤0.3 s qil.
- 20261210: 20261210: Bo'sh shisha shar ichiga SVG ikonka (mikrofon) qo'y; bo'lim almashishida oldingi sahnani halqa boshlanishidan oldin so'ndir.
