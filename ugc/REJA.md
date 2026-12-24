# plan.json formati

```json
{"reels":[{
  "slug":"aiga-pora", "hook":["AIGA *PORA*","BERDIM"], "hook_src":12.4, "hook_end":null, "hook_props":["plov"],
  "mood":3, "stamp":null, "scarf":false, "hook_two_steps":false,
  "clips":[
    {"who":"me","segs":[[31.20,33.05]],"caps":[["1 lagan *OSH*",31.25],["9 ball berasanmi?",32.30]],"fx":[["prop",31.6,"plov"]],"cut":"whip"},
    {"who":"count"},
    {"who":"ai","segs":[[36.10,38.90]],"caps":[["*YO'Q!*",36.15]],"fx":[["hit",36.15]],"tail":8}],
  "caption":"…", "why":"nega ishlaydi — egasiga bitta gap"}],
 "izoh":"egasiga umumiy izoh (ixtiyoriy)"}
```

- Hamma vaqt — **manba videoning soniyasi** (`transcript.md` dagi so'z vaqtlari), reel vaqti emas.
- `hook` — 2 qator, jami ≤5 so'z, har qatori ≤17 belgi, bitta so'z `*urg'uli*`. Lotin yozuvi.
- Ilmoq sahnasi birinchi klip ovozi ustida turadi: `hook_end` (manba soniyasi) yoki null = birinchi klip oxirigacha. 1–3,2 s.
- `hook_src` — muqova va ilmoqda ko'rinadigan yuz/Preppy mimikasi olinadigan soniya (`sheet.jpg` dan tanlang). `hook_props` — ≤2 ta buyum. `stamp` — ilmoqdagi muhr (≤14 belgi), `scarf` — Preppy'ga ro'mol.
- `who`: `me` — yozuvchi, `ai` — ilova/Preppy ovozi, `count` — 3-2-1 taranglik sanog'i (faqat cho'qqidan oldin, ≤1 marta).
- `segs` — kesiladigan bo'laklar. So'z o'rtasidan kesilmaydi: boshini so'zdan 0,05–0,1 s oldin, oxirini 0,08–0,15 s keyin qo'ying. Kerakmas pauzani tashlab, bir klipga 2–3 bo'lak yozish mumkin.
- `caps` — `[matn, so'z boshlangan soniya]`, ≤5 so'z, o'zbekcha lotin, reel boshidan oxirigacha gap bo'lgan joyda titr bor. Inglizcha gapga o'zbekcha tarjima titri; inglizchaning o'zi muhim bo'lsa, `~` bilan boshlang (≤6 so'z). `#` bilan boshlangan so'z — yopilgan blok.
- `cut` (ixtiyoriy) — shu klipga qanday kiriladi: `hard`, `whip`, `mask`, `zoom`. Qachon qaysi biri: `USULLAR.md` → «O'tish». Birinchi klipda yozilmaydi.
- `view`: `auto` yoki `cam` (videoning o'z kadri). `tail` — gapdan keyingi pauza (kadr, ≤20). `mood` — musiqa kayfiyati: 0 o'yinqaroq, 1 xavotir, 2 dramatik, 3 yengil hazil, 4 tantanali.
- Reel 14–30 s, 4–8 klip.
