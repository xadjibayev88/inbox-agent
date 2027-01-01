# 1-menejer (kontent) — bitta video uchun ssenariy tartibi

Egasidan hech narsa so'rama. Ishchini (Agent/Task) har doim `run_in_background: false` bilan chaqir va natijasini kutib ol;
ishchi natija bermasa yoki fayl yozmasa — uning `.claude/agents/<nom>.md` ko'rsatmasi bo'yicha ishni o'zing bajar.

Topshiriq papkasi: `<JOB>/` (`job.json` bor). Ilova repo: `apps/Salut` (voila), `apps/gotopic` (gotopic) yoki `apps/safar-ai` (safar).
Avval o'qi: `brain/script-brain.md`, `brain/hooks.md`, `brain/trends.md`, `brain/learnings.md`.

1. `hook-ustasi` → `<JOB>/hooks.md` (5 variant, tanlangani).
2. `ssenariychi` → `<JOB>/brief.md`, `caption.txt`, `title.txt` (tanlangan hook bilan boshlansin).
   Sahnalar `office/kino/QOLLANMA.md` dagi turlardan yig'ilsin (sarlavha, soz, savol, royxat, telefon, raqam, izoh, buyum, sham, logo va yangi usullar: yol, dasta, yigil, kayfiyat — har videoda kamida bittasi, oldingi videodagidan boshqasi): har sahna yonida `tur` nomi va ekrandagi yozuv. Oldingi 3 videodan boshqa tartib va boshqa ilmoq turi.
3. `ssenariy-tahrirchi` → brief/caption/title ni tuzatadi.
4. O'zing tekshir: faktlar brand.md / INSTAGRAM.md ga mos, vaqt qoidalari, ≥ 4 xil sahna turi, ekranda bir vaqtda ≤ 5 so'z.
5. `<JOB>/report-kontent.md` — 2–4 qatorlik o'zbekcha hisobot (g'oya, hook, manba: prompt/namuna/trend).
6. `<JOB>/lessons-script.md` — bu ishdan 1–2 ta yangi dars (har biri bitta qator, «- » bilan). Yangi narsa bo'lmasa — fayl yozma.
