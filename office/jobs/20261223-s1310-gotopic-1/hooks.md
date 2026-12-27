# Hook variantlari — gotopic-1 «Rejam vs haqiqat» (Kunlik vazifalar)

Manba: brain/hooks.md (ismim/sozingiz: izohga yozdiradigan mexanika eng yaxshi; funksiya reklamasi va ilmoq < 1000), brain/script-brain.md (ekran <= 4 so'z; hookdagi raqamlar so'z hisobiga kiradi), brain/learnings.md (interaktivning o'zi yetarli emas, yangi format kuniga <= 1), apps/gotopic/brand.md va MOTION.md (1 s ichida katta so'z yoki kursor; bitta pushti urg'u so'z).
Kodda tekshirildi: Quests.tsx «Kunlik vazifalar» sarlavhasi, 3 ta vazifa kartasi (QUEST_POOL: «{n} ball to'plang», «{n} ta dars tugating», «Hori bilan {n} ta xabar almashing»), mukofot Hori. Shuning uchun ekranga faqat shu haqiqiy matnlar chiqadi.

Ball: 1-5. T = to'xtatish kuchi, A = aniqlik (ovozsiz), I = ilovaga bog'liqlik, H = haqqoniylik.

| # | Ekrandagi matn | Nima ko'rinadi (0-1 s) | T | A | I | H | Jami |
|---|---|---|---|---|---|---|---|
| 1 | Rejam vs HAQIQAT? | Ikkiga bo'lingan kadr: chapda xira «kuniga 3 soat» o'chadi, o'ngda to'q ilova kartasi ochiladi | 4 | 4 | 4 | 5 | 17 |
| 2 | Nechta vazifa BAJARASIZ? | Qorong'i fon, «Kunlik vazifalar» kartasi 3 ta belgilanmagan qator bilan, kursor birinchisiga yaqinlashadi | 4 | 5 | 5 | 5 | 19 |
| 3 | Kuniga 3 SOAT? | Katta «3 SOAT» yozuvi, soat strelkasi aylanadi va yozuv xiralashib o'chadi | 4 | 3 | 2 | 4 | 13 |
| 4 | Bugun nechta BAJARDINGIZ? | Telefon ekranida vazifalar ro'yxati, kursor bitta qatorni belgilaydi | 4 | 3 | 4 | 5 | 16 |
| 5 | Toping: 3 ta VAZIFA | Uch qator yashirin, kursor har birini ochadi; ichida «ball», «dars», «Hori bilan xabar» | 5 | 3 | 5 | 5 | 18 |

Izoh: #3 aniq ilovasiz, «3 soat» da'vosi ilovada yo'q (haqqoniylik 4). #4 ob'ekti noaniq (nima nechta?), shuning uchun ovozsiz tushunish past. #5 «toping» kuchli, lekin nima topish kerakligi birinchi soniyada ravshan emas. #1 job g'oyasiga eng yaqin, lekin savol aniq emas.

## Tanlangan: #2 «Nechta vazifa BAJARASIZ?» (3 so'z, BAJARASIZ pushti urg'u)

Nega:
- Eng yuqori ball (19/20): savol 1-soniyada, katta so'z + haqiqiy «Kunlik vazifalar» kartasi ovozsiz ham tushunarli.
- Savol oxirgi CTA bilan bog'lanadi: «Bugun nechta vazifa bajardingiz? 1, 2 yoki 3 — izohga yozing». Raqam javobi izoh mexanikasi (sozingiz: izoh 10,4%) bilan mos, yangi «toping»-ilmoq emas.
- Yolg'on va'da yo'q: faqat so'raydi, natija va'da qilmaydi; ekranda faqat ilovadagi haqiqiy vazifa matni.
- «Rejam vs haqiqat» kontrasti yo'qolmaydi: 1-3 s da xira «kuniga 3 soat» o'chadi, keyin vazifalar birma-bir belgilanadi (brief: bu sahnaning so'zi hook so'z hisobiga kirmaydi, alohida sahna).

Ssenariy uchun eslatmalar:
- Hook so'z hisobi: 3 so'z. «1/2/3» ni hookka qo'yma, CTA sahnasiga qo'y (learnings: raqamlar hisobga kiradi).
- Vazifa matnlarini aynan Quests.tsx/QUEST_POOL dan ol; maqsad sonlari (20/30/40 ball, 1-3 dars, 3-5 xabar) kunga qarab o'zgaradi, shu sababli bitta aniq kombinatsiyani tanlab brief'da yoz. Hori — mukofot (QUESTS_BONUS), «kuniga 3 soat» faqat «rejam» tomonida, ilova da'vosi emas.
- «Kunlik vazifalar» kartasi `compact` va to'liq variantda bor; ekran so'zi hisobini brief boshida belgila (sarlavha=1 blok, har vazifa=1 blok).
- Natija 2 ta chiqishga tayanadi (hooks.md); kuniga 1 ta yangi format: bu video yangi, shu kunga boshqa yangi format qo'shma.
- Tekshirilmagan: Hangul so'zlarni lug'atda grep qilish bu hook uchun kerak emas, ssenariy bosqichida har vazifaga bitta so'z tanlanganda qil.
