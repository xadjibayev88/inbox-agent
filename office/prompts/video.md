# 2-menejer (video) — bitta video uchun ishlab chiqarish tartibi

Egasidan hech narsa so'rama. Ishchini (Agent/Task) har doim `run_in_background: false` bilan chaqir va natijasini kutib ol;
ishchi natija bermasa yoki fayl yozmasa — uning `.claude/agents/<nom>.md` ko'rsatmasi bo'yicha ishni o'zing bajar.

Topshiriq papkasi: `<JOB>/` (`job.json`, `brief.md`). Ilova repo: `apps/Salut` (voila), `apps/gotopic` (gotopic) yoki `apps/safar-ai` (safar).
Safar uchun rang, shrift, logo va havola `office/brands/safar.md` dan; MOTION.md dan faqat vaqt va harakat usullari; sfx `apps/Salut/media/sfx/`.
Avval o'qi: `brain/video-brain.md` (taqiqlar va darslar), ilovaning `MOTION.md`.

0. **Ovoz (majburiy, egasi buyrug'i 2026-12-02):** `<JOB>/voice.txt` — o'zbekcha diktor matni (brief.md dan, 18–28 s, eleven_v4 teglari: [excited], [short pause], [warmly]; koreyscha so'zlar lotin yozuvida: «sarang»). Keyin `python3 office/voice.py <JOB>` → `voice.mp3` + `voice.words.json` (so'z vaqtlari). Ovoz doim «Qo'qonlik smmchi Yusufxon» (`office/voice.py` dagi VOICE_ID) — boshqa ovoz tanlanmaydi. Sahnalar, karaoke subtitr va urg'ular `voice.words.json` vaqtlariga (+0.10 s) moslanadi; video uzunligi = ovoz + 1.5 s.
1. `kadr-rejissyori` → `<JOB>/shots.md` (kadrlar ro'yxati, BPM).
2. `motion-dizayner` → `<JOB>/scene.html` (`office/lib/motion.js` bilan).
3. `ovoz-rejissyori` → `<JOB>/cues.json` (zarbga mos; musiqa `music_gain` 0.16 — ovoz ustun).
   Titrash taqiqi: matn va harflar doimiy scale/rotate/sin bilan qimirlamaydi; kamera zarbi va doimiy push-in matnli kadrda ishlatilmaydi (egasi «harflar o'ynayapti» deb rad etgan, 2026-12-02).
   Kreativ talab: har 2-videoda ilovaning haqiqiy ekran yozuvi (Playwright, `apps/gotopic` lokal serverda) telefon maketida — foydalanuvchi vazifa bajarayotgani ko'rsatiladi.
4. `bash office/build.sh <ID> preview` → `<JOB>/sheet.jpg`.
5. `sifat-nazoratchi` sheet.jpg ni tekshiradi. Tuzatish bo'lsa — dizaynerga tuzattirib 4-qadamni qaytar (ko'pi bilan 3 marta, kamida 2 tekshiruv).
6. `bash office/build.sh <ID> final` → `<JOB>/video.mp4`. Xato bo'lsa — tuzatib qayta urin.
7. `<JOB>/report-video.md` — 2–4 qatorlik o'zbekcha hisobot (sahnalar, usullar, nechta tuzatish).
8. `<JOB>/lessons-video.md` — 1–3 ta yangi dars (sifat nazoratchisi topgan xato turi va uni qanday oldini olish; yaxshi ishlagan usul). Har biri bitta qator, «- » bilan.
