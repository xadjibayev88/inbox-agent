# Hook — 20261216-s1816-safar-1 (Safar AI, yapon tili, «Ishdagi iboralar»)

Qoida: ekranda ≤ 4 so'z, birinchi 1 soniyada o'qiladi, ovozsiz tushunarli. Voilà/Go Topic elementlari yo'q, ilova narxi aytilmaydi.
Yapon so'zlari `apps/safar-ai/src/data/course-ja.ts` dan tekshirildi: きゅうりょう (maosh), けいやくしょ (shartnoma), じきゅう (soatbay haq), «じきゅう は いくら ですか。», «けいやくしょ を よんでも いいですか。», «きゅうりょう を まだ もらっていません。» — hammasi «Shartnoma» darsida bor.
Baho: 1–5 (to'xtatish kuchi / aniqlik / ilovaga bog'liqlik / haqqoniylik).

| # | Ekran matni | Nima ko'rinadi | To'xt. | Aniq. | Ilova | Haqq. | Jami |
|---|---|---|---|---|---|---|---|
| 1 | «Maosh kelmadimi?» (2 so'z) + yozilayotgan «きゅうりょう» | Tungi fon, kursor qidiruv satriga «きゅうりょう» yozadi, so'z katta sarlavhaga aylanadi | 5 | 4 | 4 | 5 | 18 |
| 2 | «Yaponiyada ishlaysizmi?» (2) + «きゅうりょう» | 1-kadrda katta savol, ostida kursor yapon so'zini yozadi | 4 | 5 | 3 | 5 | 17 |
| 3 | «Maosh: yaponcha?» (2) | Kursor «きゅうりょう» yozadi, ostida «maosh» tarjimasi | 3 | 4 | 4 | 5 | 16 |
| 4 | «Shartnomani o'qisam bo'ladimi?» (3) | Shisha telefon egilib suzadi, chatda «けいやくしょ を よんでも いいですか。» chiqadi | 3 | 3 | 5 | 5 | 16 |
| 5 | «Soatbay haq qancha?» (3) | Chat pufagida «じきゅう は いくら ですか。» zarb bilan chiqadi | 3 | 4 | 4 | 5 | 16 |

## Tanlangan: 1 — «Maosh kelmadimi?» + kursor «きゅうりょう» yozadi

Nega:
- Eng yuqori ball (18). Savol tomoshabinning real vaziyatini (TITP/SSW ishchisi) 1-soniyada ushlaydi: «siz» to'xtatadi, vaziyat aniq (hooks.md, identity hook). Qo'rqitish va yolg'on va'da yo'q: savol shunchaki vaziyatni nomlaydi, javob — ibora.
- Ovozsiz tushunarli: o'zbekcha savol + yapon so'zi kursor bilan yozilishi (harakat o'rtasidan boshlanadi). Ekranda 2 so'z + yozilayotgan «きゅうりょう» = 3, ≤ 4 chegarasida.
- Javob videoda: so'z sarlavhaga aylanadi, so'ng chatda 3 ibora zarbda chiqadi (4 va 5-variantlarning va'dasi ham saqlanadi, ular alohida sahnada).
- Ilovaga bog'liq: iboralar «Shartnoma» darsidan, oxirida Safar AI logosi va havola.
- «5 ta so'z bilishingiz kerak» ochilishidan qochildi (hooks.md: ortiqcha ishlatilgan). Nemis (kun so'zlari) va polyak (so'zlar ro'yxati) videolaridan farqi: til yapon, format — vaziyat iboralari.

Izoh: natija o'lchanmagan (nashr 12-18 17:00); 1 variant bilan hukm qilmang, 1 va 2 ni A/B qilish mumkin (faqat birinchi ~3 s almashadi). Yapon iboralarining o'qilishi kursdagi yozuv bilan bir xil; tarjimalar kursdan.
