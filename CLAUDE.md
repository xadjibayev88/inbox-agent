# inbox-agent — Claude uchun

Egasi o'zbekcha yozadi; javoblar o'zbekcha (lotin). Bu repo egasining barcha akkauntlariga kelgan xabarlarni boshqaradi.

- Miya: `brain/rules.md` (qoidalar, har javobdan oldin o'qiladi), `brain/log.jsonl.enc` (barcha xabarlar va javoblar), `brain/state.json.enc` (holat). Ikkalasi `BRAIN_KEY` bilan shifrlangan. Repo public: shaxsiy ma'lumotni ochiq faylga yozma.
- Asosiy ofis va kompaniya xotirasi: `xadjibayev88/status-videos` (CLAUDE.md, `brain/memory.jsonl`, `.claude/agents/`). Kontent ishlari o'sha ofis qoidalari bo'yicha bajariladi.
- `task.yml` orqali kelgan topshiriqda: ishni bajar, fayllarni `work/` ga qo'y, egasiga javobni `answer.md` ga yoz (u Telegram'ga ketadi va repoga saqlanmaydi). `work/` public, unga shaxsiy ma'lumot qo'yma.
- Qoidalar: pul sarflanmaydi, fayllar o'chirilmaydi, savdo maslahati berilmaydi, faqat tekshirilgan faktlar, kalitlar hech qachon faylga yozilmaydi.
