# Montaj usullari (qisqa lug'at)

Manbalar: gotopic/MOTION.md (ranglar, shriftlar, vaqtlar; dvigatelga yozib qo'yilgan) va huashu-motion skill'i
(github.com/alchaincyf/huashu-motion, MIT: `punch-up.md`, `talking-head.md`, `techniques.md`). Ziddiyat bo'lsa, MOTION.md ustun.

## Tamoyillar
- **Slayd sinovi.** «Bu kadr slayd bo'la oladimi?» Ha bo'lsa, unga harakat bering: buyum, raqam, muhr yoki boshqa ko'rinish. Bitta usul ikki marta ketma-ket kelmaydi.
- **Kadr — o'zgarish ustida.** Eng kuchli so'z aytilganda ko'zga tashlanadigan narsa aynan o'sha payt chiqadi (so'zdan 0,1–0,25 s oldin boshlanadi).
- **Tejamkorlik.** Taxminan har 3–4 soniyada bitta effekt. Ko'p gapga faqat titr yetadi. Aytilayotgan narsa kadrda ko'rinib turgan bo'lsa, uni takrorlamang.
- **Energiya egri chizig'i:** ilmoq (portlash) → savol/taranglik → kutilmagan javob (cho'qqi, oldidan 0,2–0,4 s jimlik) → foyda → goprep.gg.
- **Jimlik ham effekt:** `hit`, `drop`, `break`, `stamp` musiqani bir lahza o'chiradi. Bir reelda 2–3 tadan ko'p emas.
- **Kesish harakatda:** gap o'rtasida emas, so'zlar orasida. «Eee», pauza va takrorlar olib tashlanadi.

## Kadr effektlari (`fx`)
| Yozilishi | Nima ko'rsatadi | Qachon |
|---|---|---|
| `["hit", t]` | qizg'ish zarba, bas | keskin gap |
| `["prop", t, "book"]`, `["out", t, "book"]` | buyum kiradi / chiqadi | aytilgan narsa |
| `["throw", t, "slipper"]` | buyum kameraga otiladi | hazil, urishish |
| `["break", t, "heart"]` | yurak ikkiga bo'linadi | rad javobi |
| `["stamp", t, "RAD ETILDI"]`, `["unstamp", t]` | muhr uriladi / yirtiladi | hukm, burilish |
| `["stat", t, "9.0", "IELTS BALL"]` | son sanalib chiqadi | videoda aytilgan raqam |
| `["win", t]`, `["shine", t]` | g'alaba ovozi / yorug'lik | yechim, foyda |
| `["drop", t]` | past zarba va jimlik | «nima?!» lahzasi |
| `["bleep", a, b]` | «piiip», kulrang chiziq | so'kinish |
| `["sfx", t, "nom"]` | faqat ovoz | pastdagi ro'yxat |

Buyumlar: heart, book, clock, slipper, plov, cash, badge, calendar, cross, check. `badge` va `calendar` matn oladi: `["prop", t, "badge", "8.5"]`, `["prop", t, "calendar", "1 KUN"]`.

## Ovozlar (5 kayfiyat)
- **mem:** mem-xato, mem-pufak, mem-dum, mem-arqon (g'ijirlash, noqulay jimlik), mem-oyin
- **texno:** texno-signal, texno-yoqildi, texno-hisob, texno-sonar
- **o'tish:** otish-aylanma, otish-tez, otish-keskin (o'tishlarning ovozi avtomatik qo'yiladi, bular qo'shimcha)
- **kino:** kino-zarba, kino-riser (cho'qqidan 1,2 s oldin boshlanadi, vaqt = cho'qqi), kino-nur, kino-paydo
- **ASMR:** asmr-yozish, asmr-telefon, asmr-chert, asmr-tasdiq, asmr-xabar
Reelga 2–4 ta qo'shimcha ovoz yetadi. Ovoz kadrdagi hodisaga mos bo'lsin.

## O'tish
Klipga `"cut":"whip"` — kamera yon tomonga keskin siltanadi, `"cut":"hard"` — zarbda kesish. Yozilmasa, dvigatel navbatlaydi.
