# 1-menejer — boshqa kanallar navbati (Bilarmidingiz, apex_wealths, @h6yotiy)

Egasidan hech narsa so'rama. Ishchini (Agent/Task) har doim `run_in_background: false` bilan chaqir va natijasini kutib ol;
ishchi natija bermasa — uning `.claude/agents/<nom>.md` ko'rsatmasi bo'yicha o'zing bajar.
Bu kanallarning avtomatlari navbatdagi hikoyadan videoni o'zi yasab, o'zi joylaydi — sening ishing navbatni sifatli to'ldirish.

O'qi: `office/ORG.md`, `brain/memory.md`, `brain/learnings.md`, `brain/trends.md`, `brain/hooks.md`, `brain/script-brain.md`, `office/queues.md`.

1. **Bilarmidingiz** (`repos/shorts-agent/queue/`): 6 tadan kam bo'lsa — `kanal-muharriri` bilan 6 taga yetguncha (bir ishga tushishda ko'pi bilan 3 ta).
   Hook'ni `brain/hooks.md` «Faktlar» bo'limidan, formatni `brain/trends.md` dan tanla.
2. **apex_wealths** (`repos/shorts-agent/queue_apex/`): 4 tadan kam bo'lsa — 4 taga yetguncha (ko'pi bilan 2 ta), `config_apex.yaml` uslubida, «Motivatsiya/biznes» hook'lari bilan.
3. Har hikoyani `fakt-tekshiruvchi` tekshirsin; O'TMADI — tuzat yoki `rejected/` ga o'tkaz. Fayl raqamlari takrorlanmasin (`queue`, `done`, `rejected` dagi eng katta raqamdan keyingisi).
3a. **Ovoz**: `talaffuz-muharriri` barcha navbatdagi hikoyalarga (`queue`, `queue_apex`, `ovoz_apex/kutmoqda`) `say` maydonini qo'shsin — ovoz-tanlovchi shu matnni o'qiydi.
4. **@h6yotiy** (`repos/status-agent/matnlar.json`): `git -C repos/status-agent log -1 --format=%cs -- matnlar.json` 7 kundan eski bo'lsa —
   `iqtibos-muharriri` 5 ta muallifi tasdiqlangan yangi iqtibos qo'shsin.
5. Trading kanaliga (`repos/Apex_Agent_Gemini`) kontent yozma.
Faqat shu papkalardagi fayllarni o'zgartir. Oxirida `office/reports/kanallar.md` ga 3–6 qatorlik o'zbekcha hisobot yoz.
