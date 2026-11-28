# Yangi motion promptlar va usullar (prompt-ovchi yozadi) — yangilangan: 2026-11-28

Qamrov: Voilà! (fransuz) va Go Topic (koreys) reklama videolari. Faqat g'oya/usul olinadi, birovning tayyor videosi emas. Matnlar o'zimizning so'zlarimiz bilan yozilgan.
`office/prompts_new.json`: bo'sh `[]` — prompt-motion.com dan yangi yozuv kelmagan; qidiruvda ham shu sayt sahifasi topilmadi (tekshirilmadi, to'qilmadi).
Natijalar sifatsiz/ikkilamchi manbalardan; ular yo'nalish beradi, isbot emas. Prompt kutubxonasi (239 ta) — `gotopic/prompt-library/`.

## ENG YAXSHI 3 TA
1. **Haqiqiy ekran + tuzilgan sahna rejasi (U1)** — eng mos: ref-14 uslubiga to'g'ridan-to'g'ri tushadi, 2026 trendi ham shu tomonga (ekran yozuvi ulushi 22/60 dan 25/40 ga o'sgan, bitta sotuvchi namunasi).
2. **Avval reja, keyin kod; dizayn belgilarini aniq yozish (U2)** — Claude "xavfsiz, umumiy" effekt beradi, aniq belgilar bilan sifat ko'tariladi.
3. **Mute-birinchi 3 soniya + kinetik tipografiya (U3)** — Reels/Shorts ovozsiz ko'riladi; matn asosiy qahramon.

## Usullar va promptlar

### U1. Haqiqiy ekran + tuzilgan sahna rejasi
- Tavsif: ilovaning haqiqiy ekranlarini (ikonka, dars, olov sanagichi) 3D perspektivada kartalarga qo'yish, ustida kursor bosadi, yozadi, belgilaydi; harakat yengil va tetik (tactile) bo'lsin, yuklanish holati ko'rsatilmasin.
- Prompt (o'zbekcha qoralama): "9:16, 15 s. Sahnalar: 0-2 bildirishnoma tushadi; 2-4 ilova ikonkasi ekranni to'ldiradi; 4-9 dars ekrani, so'z plitalari javobga uchadi, kursor bosadi; 9-12 olov 364 dan 365 ga; 12-15 maskot va logo. Har o'tishda whoosh, bosishda click/pop. Spring easing, 3D tilt 8-12 daraja."
- Moslash: Voilà! — Vivi va fransuz so'zlari; Go Topic — Hori va Hangul plitalari. Ranglar va shrift faqat ilovaning MOTION.md dan.
- Manba: https://advids.co/blog/ui-animation-motion-design-trends (bitta vositaning namunasi, raqamlar ehtiyotkorlik bilan); https://lummi.ai/blog/animation-trends-2026

### U2. Avval reja so'rash, so'ng kod (Claude bilan)
- Tavsif: promptda dizayn belgilarini aniq berish (rang, easing, davomiylik, maksimal elementlar), Claude'dan avval sahna rejasi, keyin HTML/GSAP kodi so'rash; shunda umumiy effektlar kamayadi.
- Prompt: "Avval sahna jadvalini yoz (vaqt, element, harakat, easing, SFX). Men tasdiqlagandek qabul qil. Keyin faqat shu jadval bo'yicha seek(t) bilan boshqariladigan HTML yoz. Har sahnada kamida bitta o'tish: niqob ochilishi, masshtab kesishi yoki 3D aylanish."
- Moslash: ofis `office/lib/motion.js` va `office/build.sh` bilan mos (HTML + seek(t)). Egasidan so'ralmaydi — reja o'zimiz tekshiramiz (sifat-nazoratchi).
- Manba: https://uxplanet.org/complex-animated-effects-design-in-claude-code-b5cae7010b20?gi=a331f4f23c9a (obuna ortida, qisqa mazmuni qidiruvdan)

### U3. Kinetik tipografiya, ovozsiz ham tushunarli
- Tavsif: matn — asosiy element: so'z-ba-so'z niqobdan chiqish, bo'g'inlar ketma-ket yonishi, o'zgaruvchan shrift og'irligi; birinchi 3 s ovozsiz ham qiymatni aytsin; sarlavha tez hal bo'lsin (ma'noni kechiktirmasin).
- Prompt: "Sarlavha so'zlari 0.12 s oraliq bilan pastdan niqob ichida ko'tariladi, asosiy so'z gradient nur bilan ajraladi, atrofida ingichka halqa aylanadi. Matn har doim xavfsiz zonada (yuqori/pastdan 12%)."
- Moslash: Go Topic — Hangul bo'g'inlari karaoke tarzida yonadi (pop SFX); Voilà! — fransuzcha ibora ostida o'zbekcha tarjima.
- Manba: https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/ ; https://autoae.online/blog/motion-graphics-trends-2026 (sotuvchi blogi, yo'nalish uchun)

### U4. HTML dan videoga (HyperFrames uslubi)
- Tavsif: Claude GSAP asosli HTML kompozitsiya yozadi, renderer kadrlarni MP4 ga aylantiradi (Playwright + FFmpeg). Bizning ofis xuddi shu printsipda ishlaydi.
- Foyda: kadr-kadr deterministik render; qayta-qayta tuzatish oson. Tashqi vosita o'rnatilmaydi (pul/kalit yo'q) — faqat g'oya.
- Manba: https://developers.heygen.com/motion-graphics.md ; https://blog.mean.ceo/how-to-make-a-product-video-with-opus-5-5/

### U5. GSAP vaqt/easing qoidalari (skill g'oyasi)
- Tavsif: timing tokenlari: kirish 0.35-0.5 s (power3.out), chiqish 0.2-0.3 s, ketma-ketlik oralig'i 0.06-0.12 s, bir sahnada bitta asosiy harakat va 2 ta ikkilamchi.
- Moslash: `office/lib/motion.js` ga davomiylik/easing konstantalari sifatida kiritish mumkin (hozir o'zgartirilmadi).
- Manba: https://uxplanet.org/want-to-create-animations-with-claude-code-try-these-5-github-repositories-8f5c5bb24908 ; https://www.taskade.com/prompts/design/motion-design-prompt

### U6. Mute-birinchi ilova reklamasi
- Tavsif: do'kon va feedlarda video ovozsiz boshlanadi: 0-3 s ichida natija (olov 365, "A1 dan C2 gacha") ko'rinsin; yozuvlar katta; oxirida logo + havola. Eksport 1080x1920, 30 fps, H.264 (App Store talabi).
- Moslash: ikkala ilova; havola profilda/brand.md dan.
- Manba: https://autoae.online/blog/how-to-make-a-mobile-app-launch-video-without-after-effects

### U7. Brend logo harakati: kichik mikro-harakat + yumshoq 3D chuqurlik
- Tavsif: oxirgi logo kartasi uchun: ikonka yengil 3D burilib turadi, soya yumshoq, nur chizig'i o'tadi; haddan tashqari effektsiz.
- Moslash: Vivi/Hori maskoti ikonka yonida bir ko'z qisadi; ilova ikonkasi — haqiqiysi.
- Manba: https://www.renderforest.com/blog/logo-animation-trends

### U8. Brauzerda bitta prompt bilan GSAP reklama (artifact usuli)
- Tavsif: bitta promptda sahna, o'lcham, GSAP vaqt chizig'i va eksport (MediaRecorder) so'raladi; sifat past (854x480), shuning uchun faqat tezkor eskiz sifatida.
- Moslash: g'oyani tezda sinash uchun; yakuniy video baribir `office/build.sh final` orqali.
- Manba: https://dev.to/whitefoxx/skip-remotion-setup-generate-videos-in-browser-with-just-a-prompt-4pnl

## Kuzatuv ro'yxati (kelajak qidiruv)
- prompt-motion.com ning yangi yozuvlari `office/prompts_new.json` ga tushganda shu faylga qo'shiladi (mavjudlari o'chirilmaydi).
- Topilgan kutubxonalar (faqat g'oya olish uchun, nusxa ko'chirilmaydi): https://youmind.com/video-prompts/motion-design-system-prompt-12035 , https://youmind.com/video-prompts/gsap-threejs-motion-video-prompt-11703 , https://github.com/nomaan5541/motionsites-prompt-collection
- Mualliflik: ularning promptlari matni qayta ishlanib, ilova uchun o'zimizniki qilinadi; litsenziya aniq bo'lmaguncha so'zma-so'z olinmaydi.
