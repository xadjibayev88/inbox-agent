# Hook variantlari — 20261129-s0252-voila-2 (Voilà!, «Fransuzcha gapirishning 5 bosqichi»)

Manba: `brain/hooks.md` (Voilà! #5, #1, #3), `brain/script-brain.md` (ilmoq 0–1 s, ekran matni ≤ 4 so'z), `brain/learnings.md` (hali statistika yo'q — ballar mantiqiy baho, o'lchangan natija emas), `apps/Salut/brand.md`, `apps/Salut/MOTION.md`, `apps/Salut/README.md` (haqiqiy funksiyalar: Vivi AI ustoz, mikrofonli ovozli suhbat, A1→C2 kurs, so'z banki mashqi, XP/seriya).

Videoning va'dasi (hook bajarishi shart): 5 ta raqamlangan bosqich — «Bonjour» ni qoqilib yozish, Vivi oldida qotib jimlik, so'z plitalari bilan mashq, mikrofon shar bilan birinchi to'liq jumla, «Voilà!» — erkin suhbat; nuqta 1→5 sakraydi, oxirida logo morfi.
Funksiya tekshiruvi (script-brain darsi): har bosqich README'da bor (erkin yozish, so'z banki, Vivi ustoz, mikrofon/ovozli suhbat, «erkin suhbat» stsenariysi). Olib tashlanadigan tasdiqlanmagan funksiya yo'q.

Ball: 1–5. Mezonlar: T = to'xtatish kuchi, A = aniqlik (ovozsiz tushuniladimi), I = ilovaga bog'liqlik, H = haqqoniylik (yolg'on va'da yo'q).

| # | Ekrandagi matn (≤ 4 so'z) | Nima ko'rinadi (0–1 s) | T | A | I | H | Jami |
|---|---|---|---|---|---|---|---|
| 1 | Fransuzcha gapirish: 5 bosqich | Qorong'i fonda katta sarlavha, ostida 1–5 faol nuqtali ro'yxat; nuqta «1» ga sakraydi, kursor «Bonjuor» deb xato yozadi | 4 | 5 | 4 | 5 | 18 |
| 2 | Qotib jim qolasizmi? | Vivi chaqqon «Bonjour !» deydi, javob pufagi bo'sh, kursor miltillab turadi | 5 | 4 | 3 | 5 | 17 |
| 3 | Vivi bilan birinchi jumla | Shisha mikrofon shar yonadi, Vivi chat pufagi zarb bilan chiqadi | 3 | 4 | 5 | 4 | 16 |
| 4 | 1-bosqich: Bonjour | Telefon ekrani 20° egilib suzadi, darsda «Bonjour» yoziladi, +10 XP oltin rangda | 2 | 3 | 5 | 5 | 15 |
| 5 | Jimlikdan «Voilà!» gacha | Nuqta 1 dan 5 gacha tez sakraydi, oxirida mikrofon shar to'liq ekranga o'sadi | 3 | 3 | 4 | 4 | 14 |

Izohlar:
- #1: aniq yoy va'dasi (hooks.md Voilà! #5, trend A.1 «5 Stages of Being»), job.json g'oyasi bilan bir xil; faol nuqtali ro'yxat va raqam ovozsiz ham tushuniladi. Qoqilib yozilgan «Bonjuor» birinchi sekundda kichik hazil-burilish beradi. Vivi 1–3 s da chiqadi (I = 4). Va'da to'liq bajariladi.
- #2: problem-first (hooks.md Voilà! #1), to'xtatish eng kuchli — tomoshabin o'zini taniydi. Lekin «5 bosqich» yoyi e'lon qilinmaydi, oxirigacha ko'rish sababi kuchsizroq; ilova logosi/ekrani hali ko'rinmaydi (I = 3).
- #3: funksiyaga eng yaqin (README: mikrofon, ovozli suhbat), ammo muammo yo'q, oddiy funksiya e'loni kabi (T = 3). «Birinchi jumla» — tomoshabinga natija va'dasi kabi tuyulishi mumkin (H = 4).
- #4: demo-first, haqqoniy, lekin sarlavha o'zi to'xtatmaydi va «1-bosqich» nimaning bosqichi ekanini aytmaydi (T = 2, A = 3).
- #5: chiroyli yoy, ammo «Jimlik» va «Voilà!» kontekstsiz ovozsiz tushunarsiz (A = 3); tez sakrash «tez o'rganasiz» degan yashirin va'daga yaqin (H = 4).

## Tanlangan: #1 — «Fransuzcha gapirish: 5 bosqich»

Nega:
1. Eng yuqori ball (18/20): aniqlik va haqqoniylik bo'yicha eng kuchli, to'xtatish ham yaxshi.
2. Hook videoning tuzilmasini o'zi e'lon qiladi (5 sahna, nuqta 1→5) — raqamli yoy oxirigacha ko'rishga undaydi (hooks.md Voilà! #5).
3. Ovozsiz tushunarli: 4 so'z, katta Unbounded sarlavha, faol nuqtali ro'yxat — MOTION.md (1–4 so'z, 1-soniyada katta so'z yoki kursor) ga mos.
4. Har bosqich ilovaning haqiqiy funksiyasi; muddat, natija yoki raqam va'dasi yo'q.

Ijro eslatmalari (0–1 s): fon `#0B0D24`, sarlavha Unbounded 800–900, «5» pushti `#FF8FD0`; ro'yxat Onest, faol nuqta binafsha `#B49CFF`, qolganlari xira; kursor «Bonjuor» yozadi, 1.0 s da harflar tuzalib «Bonjour» bo'ladi va niqobli o'tish bilan 1-bosqich sahnasi ochiladi. Easing eksponensial ease-out, sakrovchi emas. Hookda narx/obuna yo'q.

Zaxira (A/B sinov uchun, tana o'sha, faqat birinchi ~3 s almashadi): #2 «Qotib jim qolasizmi?».
