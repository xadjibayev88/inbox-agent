# 3D studiya — har video shu usulda (egasi 2026-12-25)

Egasi: «videolar juda oddiy bo'lgan, eng zo'r motion, smooth usulda yasasin, har doim shu usulda». Endi `scene.html` yozilmaydi: `<JOB>/kino.json` yoziladi, 3D sahnani (hajmli harflar, yorug'lik, soya, kamera parvozi, motion blur) dvigatelning o'zi chizadi.

## Ish tartibi
1. `<JOB>/kino.json` ni yoz (pastdagi maydonlar). Namunalar: `office/kino/namuna/*.json` (nusxa ko'chirma, tartibini o'zgartir).
2. `python3 office/kino/tekshir.py <JOB>` — vaqt, o'qish tezligi, uzunlik, shriftdagi belgilar, rasmlar va **oldingi videolarga o'xshashlik** tekshiriladi. Xatolar ro'yxatini tuzat. Toza bo'lsa `cues.json` (tovushlar) o'zi yoziladi — qo'lda yozilmaydi.
3. `bash office/build.sh <ID> preview` → `<JOB>/sheet.jpg` (12 kadr). Ko'r va tuzat.
4. Oxirgi video avtomatda parallel chiziladi, `final` ni sen ishga tushirmaysan.

## kino.json
```json
{"app": "gotopic|voila|safar|apexory", "muhit": "studio|tun|osmon", "duration": 24, "urug": 11, "rang": 0, "sahnalar": [...]}
```
- `muhit`: `studio` — yorug' rangli studiya, `tun` — qorong'i, neon halqa, `osmon` — bulutlar ustida. Ketma-ket ikki video bir xil muhitda bo'lmaydi (tekshiruvchi rad etadi).
- `urug` — istalgan son (bezaklar, tovushlar, kirish usuli shundan). `rang` 0–4 — fon ranglari tartibi.
- Har sahnada `tur` va `t` (boshlanish soniyasi). Birinchisi `t: 0`, oxirgisi `logo`. Ovoz bor bo'lsa `t` lar `voice.words.json` dagi so'z vaqtidan olinadi (+0,10 s), `duration` = ovoz + 1,5 s.
- Matnda rangli so'z: `*yulduzcha*`. Qator bo'lish: `\n` (odatda kerak emas, o'zi bo'ladi). `'` belgisi o'zi `ʻ` ga aylanadi.

| tur | maydonlar | qachon |
|---|---|---|
| `sarlavha` | `matn` (≤34 belgi), `ost`, `usul` (tik, chuqur, aylan, tush, tiniq — harflar xiradan tiniqlashadi) | ilmoq, katta fikr |
| `soz` | `xorij`, `oqilish`, `mano`, `izoh`, `raqam`, `ochil` (kartaning aylanish vaqti) | bitta so'z: o'ylatib, keyin ochish |
| `savol` | `savol`, `javoblar` (2–4 ta, ≤16 belgi), `togri` (0 dan), `ochil` | viktorina, izoh yig'adi |
| `royxat` | `matn`, `qatorlar: [{xorij, mano, t, tur}]`, `qolsin` | 2–4 ta so'z ketma-ket (`tur`: maqsad — yashil, stop — qizil) |
| `telefon` | `rasm` (bitta yoki `[{f, t}]`), `matn`, `chip`, `surish: [[t, 0..1]]`, `bos: [{x, y, t}]` | ilovaning haqiqiy ekrani |
| `raqam` | `son`, `qosh`, `izoh` | bitta kuchli va **tasdiqlangan** raqam |
| `izoh` | `matn`, `misol`, `javob` | «izohga yozing» chaqirig'i |
| `buyum` | `nom`, `matn`, `ost` | 3D buyum: olov, tanga, chaqmoq, baliq, soyabon, kubok, nishon, quloqchin, kitob, film, yulduz, qalqon, belgi, medal, suhbat, kompas, taqvim, harf, sovga |
| `sham` | `matn`, `darajalar: [{matn, y, tur: maqsad\|stop}]`, `yonalish` | Apexory: sham grafik |
| `logo` | `shior`, `havola`, `matn`, `usul` (aylan, yigil) | oxiri (≥2,2 s); `yigil` — rangli bo'laklar ilova belgisiga yig'iladi |
| **`yol`** | `nuqtalar: [{matn, t}]` (2–4 ta, ≤18 belgi), `matn` | 3D xaritada yorug' yo'l o'sib boradi, oxirgi nuqta yashil: bosqichlar, reja, o'quv yo'li |
| **`dasta`** | `kartalar` (3–5 ta, ≤18 belgi), `tanla` (0 dan), `ochil`, `matn` | kartalar yoyiladi, to'g'risi aylanib oldinga chiqadi: tanlov, «qaysi biri?» |
| **`yigil`** | `rasm`, `sozlar` (3–6 ta, ≤12 belgi), `matn` | so'zlar uchib telefonga yig'iladi: lug'at, «hammasi bitta joyda» |
| **`kayfiyat`** | `holatlar: [{ob, matn, t}]` (2–4 ta; `ob`: kun, yomgir, shom, tun), `matn` | osmon o'zgaradi, yozuv ag'dariladi: kun tartibi, seriya, «har doim vaqt bor» |

**Har videoda qalin yozilgan to'rttadan kamida bittasi bo'ladi (egasi 2027-01-01: «shu namunalar har bir videoda ishlatilsin»), ketma-ket ikki videoda bittasi takrorlanmaydi — tekshiruvchi rad etadi.** Usullar manbasi: `status-videos/docs/motion-vexio-usullari.md` (faqat usul olingan; u yerdagi video, logo va matn ko'chirilmaydi).

Ilova ekranlari tayyor: `office/kino/ekran/<ilova>/*.jpg` (haqiqiy ilovadan olingan, «Ilova ekranlari» ishi har oyning 1-kuni va qo'lda yangilaydi). Boshqa sahifa kerak bo'lsa — `ekran.mjs` dagi `SAHIFA` ga qo'shiladi.

## Zo'r video qoidalari
- Birinchi kadr — ilmoqning o'zi, to'liq o'qiladi: savol, g'alati fakt yoki xato. «Salom», ilova nomi yoki «bugun o'rganamiz» bilan boshlanmaydi.
- 5–8 sahna, kamida 4 xil tur, bitta videoda bitta fikr. Har sahnada ko'zga bitta narsa.
- Matn shoshilmasdan o'qilsin (egasi: «yozuvlar tez almashyapti»). Tekshiruvchi soniyani o'zi hisoblaydi.
- Javobni darhol bermang: `soz.ochil` va `savol.ochil` gacha 2–4 s kutiladi.
- Bitta videoda bir xil tur ketma-ket kelmasin (`soz` → `soz` faqat seriya formatida).
- Matn joyida qimirlamaydi, harakat faqat kirish, aylanish va kamera parvozida — dvigatel shunday qilingan, o'zgartirma.
- Faktlar, tarjimalar va raqamlar tekshirilgan bo'lsin. Boshqa ilovalarning logosi, qahramoni, K-drama kadrlari ishlatilmaydi.
- Apexory: foyda va'dasi yo'q, `caption.txt` da xavf ogohlantirishi bor (oxirgi kartada o'zi chiqadi).

## Yangi narsa qo'shish
Yangi sahna turi — `bloklar.js` yoki `usullar.js` (qaytaradi `{g, at(t), tez(t)}`, hammasi faqat `t` dan) + `tekshir.py` dagi `TUR` va `CHEGARA`. Yangi buyum — `gotopic/tools/hud3d/scene.js` da chizilib, `buyum.js` ga. Kadrlar: `node office/kino/render.mjs <JOB> <papka> --rasm 1,5,9`.
