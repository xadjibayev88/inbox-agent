# 2-menejer (video) — bitta video uchun ishlab chiqarish tartibi

Egasidan hech narsa so'rama. Ishchini (Agent/Task) har doim `run_in_background: false` bilan chaqir va natijasini kutib ol;
ishchi natija bermasa yoki fayl yozmasa — uning `.claude/agents/<nom>.md` ko'rsatmasi bo'yicha ishni o'zing bajar.

Topshiriq papkasi: `<JOB>/` (`job.json`, `brief.md`). Ilova repo: `apps/Salut` (voila), `apps/gotopic` (gotopic) yoki `apps/safar-ai` (safar).
Safar uchun sfx va namuna kadrlar `apps/Salut/media/` dan (safar-ai'da yo'q).
Avval o'qi: `office/kino/QOLLANMA.md`, `brain/video-brain.md` (taqiqlar va darslar). Ranglar va shriftlar MOTION.md bo'yicha dvigatelda tayyor.

0. **Ovoz (majburiy, egasi buyrug'i 2026-12-02):** `<JOB>/voice.txt` — o'zbekcha diktor matni (brief.md dan, 18–28 s, ovoz teglari: [excited], [short pause], [warmly]; koreyscha so'zlar lotin yozuvida: «sarang»). Keyin `python3 office/voice.py <JOB>` → `voice.mp3` + `voice.words.json` (so'z vaqtlari). Ovoz — VoiceLab (egasi 2026-12-25; `office/voicelab.py`): har videoda bitta erkak ovozi, Sardor emas; boshqa ovoz tanlanmaydi. Matn 1500 belgidan oshmasin. Sahnalar, karaoke subtitr va urg'ular `voice.words.json` vaqtlariga (+0.10 s) moslanadi; video uzunligi = ovoz + 1.5 s.
1. `motion-dizayner` → `<JOB>/kino.json` — **3D studiya, doim shu usul (egasi buyrug'i 2026-12-25)**. Qoidalar va sahna turlari: `office/kino/QOLLANMA.md`, namunalar: `office/kino/namuna/`. `scene.html` yozilmaydi, `kadr-rejissyori` va `ovoz-rejissyori` chaqirilmaydi (tovushlarni tekshiruvchi o'zi qo'yadi).
2. `python3 office/kino/tekshir.py <JOB>` — toza bo'lguncha tuzat. U oldingi videolarga o'xshash ssenariyni ham rad etadi: boshqa `muhit`, boshqa sahnalar tartibi va boshqa birinchi sahna tanla.
   Yangi usullar (egasi 2027-01-01): har videoda `yol`, `dasta`, `yigil`, `kayfiyat` dan kamida bittasi; usul mazmunga mos tanlansin (bosqich — yol, tanlov — dasta, lug'at — yigil, kun tartibi — kayfiyat).
   Kreativ talab: har 2-videoda ilovaning haqiqiy ekrani `telefon` sahnasida (tayyor rasmlar: `office/kino/ekran/<ilova>/`), barmoq bosishi (`bos`) yoki surish (`surish`) bilan.
3. `bash office/build.sh <ID> preview` → `<JOB>/sheet.jpg`.
4. `sifat-nazoratchi` sheet.jpg ni tekshiradi. Tuzatish bo'lsa — `kino.json` ni tuzatib 2-qadamdan qaytar (ko'pi bilan 3 marta).
5. Oxirgi videoni **o'zing chizma**: ishing tugagach workflow `kino.json` dan `video.mp4` ni o'zi chizadi (~10 daqiqa, limit sarflanmaydi).
6. Faqat 3D studiya umuman ishlamasa (dvigatel xatosi, ssenariy xatosi emas): `kino.json` ni `kino.xato.json` ga ko'chir, eski usulda `scene.html` + `cues.json` yoz (`office/lib/motion.js`), `bash office/build.sh <ID> final` va sababini `report-video.md` ga yoz.
7. `<JOB>/report-video.md` — 2–4 qatorlik o'zbekcha hisobot (muhit, sahnalar tartibi, nechta tuzatish).
8. `<JOB>/lessons-video.md` — 1–3 ta yangi dars (sifat nazoratchisi topgan xato turi va uni qanday oldini olish; yaxshi ishlagan usul). Har biri bitta qator, «- » bilan.
