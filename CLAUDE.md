# inbox-agent — Claude uchun

Egasi o'zbekcha yozadi; javoblar o'zbekcha (lotin). Bu repo egasining barcha akkauntlariga kelgan xabarlarni boshqaradi.

- Miya: `brain/rules.md` (qoidalar, har javobdan oldin o'qiladi), `brain/log.jsonl.enc` (barcha xabarlar va javoblar), `brain/state.json.enc` (holat). Ikkalasi `BRAIN_KEY` bilan shifrlangan. Repo public: shaxsiy ma'lumotni ochiq faylga yozma.
- Asosiy ofis va kompaniya xotirasi: `xadjibayev88/status-videos` (CLAUDE.md, `brain/memory.jsonl`, `.claude/agents/`). Kontent ishlari o'sha ofis qoidalari bo'yicha bajariladi.
- `task.yml` orqali kelgan topshiriqda: ishni bajar, fayllarni `work/` ga qo'y, egasiga javobni `answer.md` ga yoz (u Telegram'ga ketadi va repoga saqlanmaydi). `work/` public, unga shaxsiy ma'lumot qo'yma.
- Qoidalar: pul sarflanmaydi, fayllar o'chirilmaydi, savdo maslahati berilmaydi, faqat tekshirilgan faktlar, kalitlar hech qachon faylga yozilmaydi.

## Video ofisi
Tuzilma va qoidalar: `office/ORG.md`. Miya: `brain/memory.md` (Claude memory'dan), `brain/learnings.md` (3-menejer yozadi).
Ishchilar: `.claude/agents/` (17 ta). Miyalar: `brain/script-brain.md`, `brain/video-brain.md`, `brain/hooks.md`, `brain/trends.md`, `brain/prompts.md`.
Tartiblar: `office/prompts/*.md`. **Video usuli — 3D studiya (egasi 2026-12-25): har video `kino.json` dan, `office/kino/QOLLANMA.md`**; eski usul (`scene.html` + `office/lib/motion.js`) faqat zaxira. Render: `bash office/build.sh <id> preview|final`. Telefondan video: Actions → «Video yasash (3D studiya)» (`kino.yml`).
Ofis egasidan hech narsa so'ramaydi; noaniq joyda xavfsiz variantni tanlab, hisobotda aytadi.
