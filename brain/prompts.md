# Yangi motion promptlar va usullar (prompt-ovchi yozadi) — yangilangan: 2026-11-28 (2-qidiruv)

Qamrov: Voilà! (fransuz) va Go Topic (koreys) reklama videolari. Faqat g'oya/usul olinadi, birovning tayyor videosi emas. Matnlar o'zimizniki.
`office/prompts_new.json`: yana bo'sh `[]` — prompt-motion.com dan yangi yozuv kelmagan.
Qidiruvdan yangi 4 manba qo'shildi: modal tipografiya (U9), hook formulalari (U10), GSAP-agent qoidalari (U11), silliqlik o'rniga tekstura (U12). Eski U1-U8 saqlangan.

## ENG YAXSHI 3 TA
1. **Avval reja, keyin kod + GSAP-agent qoidalari (U2+U11)** — Claude "xavfsiz, umumiy" effektdan qutqariladi; transform/opacity animatsiya, reduced-motion, tween tozalash — ofis kodiga to'g'ridan-to'g'ri mos.
2. **Mute-birinchi 3 soniya + hook formulalari (U3+U10)** — 85% ovozsiz ko'riladi; 10-14 so'zlik kontraryan da'vo/yoki xato ogohlantishi birinchi 3 s da.
3. **Haqiqiy ekran + tuzilgan sahna rejasi (U1)** — ikkala ilova ref-uslubiga eng yaqin; "xato qilingan" tekstura trendiga mos tarzda haddan tashqari silliq qilinmasin (U12).

## Usullar va promptlar

### U9. Modal kinetik tipografiya (akademik, yangi usul)
- Tavsif: harf vektor konturidan tabiiy tebranish rejimlari chiqarilib, kam sonli rejim bilan davriy (loopga mos) harakat; shakl o'zgarmaydi, harakat alohida. Diffusion modeli faqat amplituda/faza beradi. Bizga: harf "egilib" ma'noni bildiradi, lekin o'qilishi saqlanadi.
- Moslash: Go Topic — Hangul bo'g'ini bosh harfga tashlanib "rank up" degani; Voilà! — fransuz so'zi contortion. `motion.js` da oddiy analog: SVG path ni 2-3 sine rejim bilan bukish.
- Manba: https://arxiv.org/abs/2609.38325 (2026-09; kodi/litsenziya tekshirilmagan — faqat g'oya)

### U10. Hook formulalari (0-3 s, 2026)
- Tavsif: 40-50% tomoshabin birinchi 3 s da qaror qiladi. Eng ishlaydigan formulalar: kontraryan da'vo ("Hisoblagichni yopishingiz mumkin"), xato ogohlantishishi ("Bu 5 xatoni qilayotganingiz"), ro'yxat teaser. 10-14 so'z, ovoz+vizual birga.
- Prompt: "0-3 s: katta sarlavha 10-14 so'z, problem ko'rinadi, kursorni harakati aniq; 3-5 s va'da; o'rtada isbot (ekran); oxiri 5 s CTA."
- Moslash: ikkala ilova; sarlavha matni brand.md/skript-brain dan.
- Manba: qidiruv xulosasi (retain) — aniq URL topilmadi, ehtiyotkorlik bilan

### U11. GSAP qoidalari AI-agentlar uchun
- Tavsif: transform/opacity animatsiya (layout emas), prefers-reduced-motion hurmati, breakpoint moslash, komponentdan chiqishda tween/ScrollTrigger kill qilish.
- Moslash: `office/lib/motion.js` tekshiruvi — bugungi koddagi tween tozalash va reduced-motion qopliligi (hozir o'zgartirilmadi, keyingi tahrirda).
- Manba: https://webflow.com/blog/animating-with-claude-and-gsap (GSAP'ning agent yo'riqnomasi iqtibos qilinadi)

### U12. Autentiklik: tekstura, qo'lda qilingan nuqson
- Tavsif: 2026 da silliqlik o'rniga grain, qog'oz tekstura, biroz "qo'lda" kechikkan harakat qadrlanadi. Reklamada ham haddan tashqari polish ishonchsiz ko'rinadi.
- Moslash: fon grain opacity ~4-8%, spring easing'ni biroz overshoot bilan; ikkala ilova.
- Manba: https://lummi.ai/blog/animation-trends-2026

### U1. Haqiqiy ekran + tuzilgan sahna rejasi
- Prompt (qoralama): "9:16, 15 s. 0-2 bildirishnoma; 2-4 ikonka; 4-9 dars ekrani, so'z plitalari javobga uchadi; 9-12 olov 364 dan 365 ga; 12-15 maskot+logo. Whoosh o'tishda, click bosishda. Spring easing, 3D tilt 8-12 daraja."
- Manba: https://advids.co/blog/ui-animation-motion-design-trends

### U3. Kinetik tipografiya
- Prompt: "Sarlavha so'zlari 0.12 s oraliq bilan niqobdan ko'tariladi, asosiy so'z gradient nur bilan, atrofida ingichka halqa. Matn xavfsiz zonada (12%)."
- Manba: https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/

### U4-U8 (avvalgi qidiruvdan, o'zgarmagan)
- U4 HTML→video deterministik render (Playwright+FFmpeg): https://developers.heygen.com/motion-graphics.md
- U5 GSAP timing tokenlari (kirish 0.35-0.5 s power3.out, oralig'i 0.06-0.12 s): https://uxplanet.org/want-to-create-animations-with-claude-code-try-these-5-github-repositories-8f5c5bb24908
- U6 mute-birinchi ilova reklamasi, 1080x1920 H.264: https://autoae.online/blog/how-to-make-a-mobile-app-launch-video-without-after-effects
- U7 logo mikro-harakat + yumshoq 3D: https://www.renderforest.com/blog/logo-animation-trends
- U8 brauzerda bitta prompt bilan eskiz (sifat past): https://dev.to/whitefoxx/skip-remotion-setup-generate-videos-in-browser-with-just-a-prompt-4pnl

## Kuzatuv ro'yxati
- prompt-motion.com yangi yozuvlari `office/prompts_new.json` ga tushganda shu yerga qo'shiladi.
- Sotuvchi bloglari (autoae, renderforest) — yo'nalish uchun, isbot emas. U9 va U10 manbalari kuchsiz (ko'rsatilmagan URL / oldindan chop etilgan maqola) — keyingi qidiruvda kuchaytiriladi.
- Mualliflik: promptlar va usullar ilova uchun o'zimizniki qilib qayta yoziladi; litsenziya aniq bo'lmaguncha so'zma-so'z nusxa olinmaydi.
