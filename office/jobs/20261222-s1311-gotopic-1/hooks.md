# Hook variantlari — 20261222-s1311-gotopic-1 (Go Topic, talaffuz-quiz)

Qoida: ekranda <=4 so'z (raqam ham sanaladi, Hangul = 1 so'z), 0-1 s da savol + katta koreyscha so'z, ovozsiz tushunilsin.
Ball 1-5: T = to'xtatish kuchi, A = aniqlik (ovozsiz), I = ilovaga bog'liqlik, H = haqqoniylik.
Fon: brain/hooks.md (ismim/sozingiz = shaxsiy yoki o'zi yozadigan javob ishlagan; ilmoq/funksiya reklamasi <1000), brain/trends.md C.13 (talaffuz-quiz), learnings (interaktiv o'zi yetarli emas, oxirgi 5 video o'rt. 342: yangi format sinov, 1 ta).
Hook so'zlari lug'atda (content/dictionary/korean-dictionary-source.jsonl) grep bilan tasdiqlandi: 닭 «chicken», 꽃 «flower», 값 «price; value». O'qilishi (dak, kkot, gap) lug'atda bo'sh, o'zimiz yozdik, nashrdan oldin tekshirilsin.

| # | Ekrandagi matn (so'z) | Nima ko'rinadi | T | A | I | H | Jami |
|---|---|---|---|---|---|---|---|
| 1 | «닭 — o'qiy olasizmi?» (3) | Qorong'i fon, 0.0 s da ulkan 닭 zarb bilan chiqadi, pastda savol niqob ortidan ochiladi; harflar qimirlamaydi | 5 | 5 | 3 | 5 | 18 |
| 2 | «3 ta qiyin so'z» (4) | Ulkan «3» plitasi, yonida 닭 꽃 값 soyasi xira; zarbda birinchisi ochiladi | 3 | 4 | 3 | 5 | 15 |
| 3 | «Buni ayta olasizmi? 꽃» (4) | Markazda ulkan 꽃, tepada savol; kursor mikrofon shisha pillini bosadi | 4 | 5 | 5 | 5 | 19 |
| 4 | «Koreyscha o'qiy olasizmi?» (3) | Ulkan 값 va ostida savol; Hangul harflari ㄱ ㅏ ㅂ ㅅ ajralib turadi | 4 | 4 | 3 | 5 | 16 |
| 5 | «Hori eshitadi. Aytib ko'ring» (4) | Hori yo'lbarsi quloq tutib turadi, mikrofon shari yonadi, Hangul yo'q | 3 | 3 | 5 | 5 | 16 |

Izohlar:
- 2 da raqam hook so'z hisobini 4 ga yetkazadi va Hangul sig'maydi; 1/2/3 ni plita sahnasiga qoldiramiz (learnings: raqam hook hisobiga kiradi).
- 5 da Hangul yo'q: ovozsiz to'xtatish kuchi past, ilova bog'liqligi yuqori.
- «99% xato qiladi», «hech kim ayta olmaydi» kabi da'volar ishlatilmadi (haqiqiy statistika yo'q).

## Tanlangan: 3 — «Buni ayta olasizmi? 꽃» (19/20)

Nega:
- Savol + katta Hangul 1-kadrda, ovozsiz ham tushunarli (mikrofon belgisi «ayt» degani).
- Kursor mikrofon pillini bosadi: ilovaning Hori AI ovozli qo'ng'irog'iga to'g'ri ko'prik, oxirgi «1, 2 yoki 3 — izohga yozing» ga olib boradi.
- 3 so'z: ekranda 1 so'z qoldi (zahira), keyingi sahnalarda 1/2/3 va Hangul + o'qilishi + ma'no sig'adi.
- Haqqoniy: 꽃 «gul» lug'atda bor, hech qanday yolg'on va'da yo'q.
- Xavf: interaktivning o'zi yetarli emas (learnings, «o'zingni top» o'rt. 1 039); izoh so'rovi oxirida aniq bo'lsin, kuniga <=1 yangi format.

Keyingi sahnalar uchun so'zlar: 닭 (dak, tovuq), 꽃 (kkot, gul), 값 (gap, narx) — hook 꽃 bilan, 1-plita 닭, 2-plita 꽃, 3-plita 값 tartibida emas, 꽃 hook sifatida ko'rinib, so'ng 2-so'z sifatida qaytadi (loop).
