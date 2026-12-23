# Ssenariy miyasi (1-menejer jamoasi o'qiydi va to'ldiradi)

Har ssenariydan oldin o'qiladi. Har ssenariy tugagach «Darslar» bo'limiga 1–2 dars qo'shiladi. ≤ 120 qator.

## Tuzilma (ilova reklama videosi, 15–25 s)
1. **Ilmoq (0–1 s):** katta so'z, bildirishnoma yoki kursor bosishi — tomoshabin «bu menga» deb o'ylasin. Hook bankidan (`brain/hooks.md`) tanla.
2. **Muammo yoki istak (1–3 s):** bitta qisqa jumla.
3. **Ilova ichida (3–14 s):** 3–5 sahna, har biri BITTA funksiya, haqiqiy ekran va harakat bilan.
4. **Isbot (bir sahna):** raqam yoki natija (365 kun seriya, 30 000 so'z, A1→C2) — faqat brand.md dagi haqiqiy raqam.
5. **Yakun (oxirgi 1–1.5 s):** logo + bitta qator + havola.

## Til
- Sof o'zbekcha lotin; o' va g' uchun oddiy apostrof. Fransuz/koreys so'zlari urg'u bilan ajratiladi.
- Sarlavhada undov ketma-ketligi, KATTA harfli so'zlar, raqib nomlari yo'q.
- Ekrandagi matn ≤ 4 so'z; ovozsiz tushunilsin (Reels ko'pincha ovozsiz ko'riladi).

## Tavsif (Instagram)
- 1-qator ilmoq (≤ 8 so'z) → 2–4 qator foyda (✅) → chaqiruv «havola profilda» → 6–10 xeshteg (#fransuztili / #koreystili, #tilorganish, #uzbekistan ...).

## Darslar
- 20261207: 20261207: Plan/job g'oyasidagi K-drama iboralaridan 남주, 미안해, 사랑해 lug'atda yo'q — ssenariydan oldin har iborani course.ts / korean-dictionary-source.jsonl da grep qil, topilmasa almashtir.
- 20261207: 20261207: Lug'at jsonl da romanizatsiya bo'sh va tarjima inglizcha — o'qilishi course.ts uslubida (defissiz) yoziladi va brief'da «o'zimiz yozdik» deb belgilanadi.
- 20261207: 20261207: Voilà! kursida oy nomlari artikl bilan («le mars», «l'août») — reklamada artiklsiz yozilsa, brief'da «ixchamlashtirish» deb belgila.
- 20261207: 20261207: «Interaktiv o'yin» videolarida tavsifga ilovada yo'q funksiya («oyingizni tanlang») yozma — tavsif kursdagi haqiqiy kontentni (oy nomlari) aytsin.
- 20261216: 9 ta ibora × 1.2 s = 10.8 s: Hori va «30 000 so'z» ni bitta sahnaga birlashtir, shunda 20 s ga hook, izoh, saqlash va logo sig'adi.
- 20261216: Kun raqami o'yinida 10+ yig'indi qoidasini ekranga emas, tavsifga yoz (ekran ≤4 so'z).
- 20261208: 20261208: «Tarjima qilib bo'lmaydi» kabi da'voni lug'at izohi tasdiqlamaydi — ilmoqni savolga («bu nima?») qur, da'vo qilma.
- 20261217: 20261217: job g'oyasidagi «o'yinlar (2x XP)» kodda yo'q — 2x do'kondan olinadigan 15 daqiqalik kuchaytirgich (game.ts); ekranga faqat «2x» belgisi, narx va «o'yinlarda» da'vosi yozilmaydi.
- 20261217: 20261217: 화이팅 yana job.json da (20261208/20261213 darsi takrori) — ekranda 파이팅; ssenariydan oldin Hangul so'zni lug'atda grep qil.
- 20261208: 20261208: Jim harf haqidagi videoda kursda yozilmagan «sabab» va transkripsiyani va'da qilma — faqat kursdagi so'zni ko'rsat, jim harfni chiz, ovozni ilovaning tinglash tugmasiga qoldir.
- 20261208: 20261208: Mashq savollarida topik.ts da to'g'ri javob har doim birinchi variant — videoda variantlar tartibini aralashtir (spoyler bo'lmasin) va izohni (why) aynan o'sha savoldan ol.
- 20261208: 20261208: Hangul gap + chiplar qatori bor sahnalarda ekran so'zi hisobini brief boshida belgila (gap=1 blok, chiplar=1 blok, sanagich=1).
- 20261208: 20261208: Hookda karta/sanagich raqamlari ekran so'zi hisobiga kiradi — raqamsiz hook tanlab, 1/2/3 ni keyingi sahnaga qo'y.
- 20261208: 20261208: «Belgi/taqdir» o'yinlari brief'da «hazil» deb belgilanadi; hook va'dasi «hech qachon unutmaysiz» kabi xotira kafolatiga aylanmasin (Aqlli takrorlash faqat kuch chizig'i).
- 20261216: 20261216: Safar so'z juftlari course-<til>.ts da bir qatorda turadi (pl: 155) — brief manbasiga qator raqamini yoz; kursor yozgan matn ekranda ko'rinmasa ham so'z hisobiga kirishini aniq belgila.
- 20261216: 20261216: Safar yapon: iboralarni course-ja.ts da grep qil — job g'oyasidagi «やすみ» ibora emas, faqat so'z; kursdagi haqiqiy iborani (じきゅう は いくら ですか。) ol va dars nomini (Shartnoma) kursdan yoz.
- 20261216: 20261216: Yapon jumlasi (qat'iy matn) = 1 pufak; ekranda u + tarjima ≤4 birlik bo'lsin, kichik kartalar matnsiz (ikonka).
- 20261221: 20261221: job.json dagi «ilova ichidagi ism→Hangul ekrani» kodda yo'q (src/screens da yo'q) — ssenariydan oldin ilova funksiyasini grep qil; yo'q bo'lsa Hori chatini «namoyish» deb belgila va va'da yozma.
- 20261221: 20261221: Fakt-tekshiruvchi veb-qidiruvsiz UNVERIFIED qaytaradi — ism Hangul yozilishlarini brief'da «o'zimiz yozdik, nashrdan oldin tekshirilsin» deb qayd et.
- 20261222: 20261222: 10 katakli o'yinda har katak 1.2 s ga sig'maydi (12 s) — bitta to'r sahnasida faol katak 0.8 s, qolganlari faqat raqam; ekran so'zi faqat faol katakda (≤3).
- 20261222: 20261222: Koreys ism ma'nolarini avval lug'atda grep qil (하늘, 바다, 별, 봄, 나래, 가람, 하나 bor); 아름/다솜/슬기 ma'nosi lug'atda yo'q — «o'zimiz yozdik» deb belgila.
- 20261223: 20261223: Qidiruv funksiyasi videosi: Dictionary.tsx placeholder va «30 000 ta» matnini kodda tekshir; qidiruv so'zi (sevgi) ekran so'zi hisobiga kiradi (≤4).
- 20261223: 20261223: «Yozib beramiz» va'dasi — jamoa izohda javob beradi, ilova emas; tavsifda shunday yoz.
- 20261223: 20261223: job g'oyasidagi «kunlik so'z» ekrani src/screens da yo'q — ssenariydan oldin grep qil; faqat Result «kunlik seriya!» va Profil «Kunlik seriya» mavjud.
- 20261223: 20261223: Lug'atda 기다려 yo'q (faqat 기다려지다), 힘내 ham 힘내다 shaklida — buyruq shaklini brief'da «o'zimiz yozdik» deb belgila.
