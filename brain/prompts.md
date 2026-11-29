# Yangi motion promptlar va usullar (prompt-ovchi yozadi) — yangilangan: 2026-11-29 (3-qidiruv: U13-U15 qo'shildi)

Qamrov: Voilà! (fransuz) va Go Topic (koreys) reklama videolari. Faqat g'oya/usul olinadi, birovning tayyor videosi emas. Matnlar o'zimizniki.
`office/prompts_new.json`: yana bo'sh `[]` — prompt-motion.com dan yangi yozuv kelmagan.
Qidiruvdan yangi 4 manba qo'shildi: modal tipografiya (U9), hook formulalari (U10), GSAP-agent qoidalari (U11), silliqlik o'rniga tekstura (U12). Eski U1-U8 saqlangan.

## ENG YAXSHI 3 TA (2026-11-29)
1. **U13 bitta timeline + label'lar + kursor vaqtlari** — manba o'qildi, aniq raqamlar bor; ref-14 (15 s, kursor, plitalar) uslubiga to'g'ridan-to'g'ri mos. Voilà!: "Seriyani saqla" 364->365; Go Topic: so'z plitalari -> javob.
2. **U14 bitta uzluksiz kadr + loop yopilishi** — kesishsiz morf zanjiri (tugma->chat->natija->logo) ikkala ilovaga Vivi/Hori chat pufagi bilan moslanadi; faqat tuzilma olinadi.
3. **Mute-birinchi 3 s + hook formulalari (U3+U10)** va GSAP-agent qoidalari (U2+U11) — saqlandi; U12 tekstura (haddan tashqari silliq qilma).

## Usullar va promptlar

### U13. Bitta timeline + nomlangan label'lar (ssenariy ma'lumot sifatida)
- Tavsif: sahna/kursor yo'li/vaqtlar alohida ma'lumot faylida; bitta `gsap.timeline()`; label'lar foydalanuvchi harakatidan ("click Add"), qolgani offset bilan — sahna qo'shilsa qayta vaqtlash shart emas. Kursor: ≈0.4-0.6 s qisqa, 0.7-1.0 s uzun yo'l, decel ease; bosish = kichrayish + to'lqin + overshoot; stagger ≈70 ms; muhim harakatdan keyin ~1.4 s pauza; yozish — chiziqli tezlik; 0 pozitsiyada reset bloki; 2-siklni tekshir.
- Moslash: `motion.js` sahna qurilishi; ref-14 uslubidagi 15 s reklama (kursor+plitalar). Bosh prompt: "label'larni foydalanuvchi harakatidan nomla, reset bloki qo'sh, easing va pauzani asosla."
- Manba: https://dev.to/vein05/professional-scripted-product-demos-with-gsap-with-claude-32bf (o'qildi)
### U14. Bitta uzluksiz kadr: tugma -> chat -> pleyer -> logo, loop yopiladi
- Tavsif: kesishsiz bitta "take"; har morf ~0.8 s eased; pill -> spinner -> galochka -> yozish nuqtalari -> bubble; kamera slayderga, so'ng tugmaga zoom; oxirida tugma logoga aylanib birinchi kadrga qaytadi. Sinov uchun: 1 palitra, 1 aksent, bouncy spring/zarra/glow taqiqi.
- Moslash: Voilà!/Go Topic — Vivi/Hori chat pufagi -> to'g'ri javob galochkasi -> olov hisoblagichi -> logo. Faqat tuzilma g'oyasi; matn/rang o'zimizniki (muallif litsenziyasi sahifada ko'rsatilmagan).
- Manba: https://youmind.com/video-prompts/product-launch-motion-template-11604 (o'qildi, 2026-09-28)
### U15. Prompt kutubxonalari (kuzatuv, o'qilmagan)
- YouMind video-prompts, AutoAE, Taskade "Motion Design Prompt" (timing token + easing) — qidiruvda chiqdi, ichi tekshirilmadi: https://youmind.com/video-prompts/motion-design-system-prompt-12035 , https://www.taskade.com/prompts/design/motion-design-prompt . Spring boshlang'ich qiymat (manbalar farqli): stiffness 170/damping 26 yoki 300/25; tugma bosilishi scale ≈0.97, 150-200 ms.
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
