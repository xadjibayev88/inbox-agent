# Yangi motion promptlar va usullar (prompt-ovchi yozadi) — yangilangan: 2026-12-01 (U16-U18 qo'shildi)

Qamrov: Voilà! (fransuz) va Go Topic (koreys) reklama videolari. Faqat g'oya/usul olinadi, birovning tayyor videosi emas. Matnlar o'zimizniki.
`office/prompts_new.json`: yana bo'sh `[]` — prompt-motion.com dan yangi yozuv kelmagan.
Bu safar 3 qidiruv: Remotion+Claude (U16), screencast-birinchi trend (U17), kinetik tipografiyada o'qilish/jilovlanish (U18).

## ENG YAXSHI 3 TA (2026-12-01)
1. **U13 bitta timeline + label'lar + kursor vaqtlari** — aniq raqamlar bor; ref-14 (15 s, kursor, plitalar) uslubiga mos. Voilà!: "Seriyani saqla" 364->365; Go Topic: so'z plitalari -> javob.
2. **U17 haqiqiy ekran (screencast) birinchi** — 2026 da screencast uslubi motion-grafikadan o'zib ketgan; ikkala ilovaning haqiqiy dars ekrani + yengil motion qatlam. Eng amaliy yo'nalish.
3. **U14 bitta uzluksiz kadr + loop yopilishi** — kesishsiz morf zanjiri (tugma->chat->natija->logo), Vivi/Hori pufagi bilan. Qo'shimcha: U3+U10 mute-birinchi 3 s hook, U18 o'qilish qoidasi.

## Usullar va promptlar
### U13. Bitta timeline + nomlangan label'lar (ssenariy ma'lumot sifatida)
- Tavsif: sahna/kursor yo'li/vaqtlar alohida ma'lumot faylida; bitta `gsap.timeline()`; label'lar foydalanuvchi harakatidan ("click Add"), qolgani offset bilan. Kursor: 0.4-0.6 s qisqa, 0.7-1.0 s uzun yo'l, decel ease; bosish = kichrayish + to'lqin + overshoot; stagger ≈70 ms; muhim harakatdan keyin ~1.4 s pauza; 0 pozitsiyada reset bloki; 2-siklni tekshir.
- Moslash: `motion.js` sahna qurilishi; 15 s reklama. Bosh prompt: "label'larni foydalanuvchi harakatidan nomla, reset bloki qo'sh, easing va pauzani asosla."
- Manba: https://dev.to/vein05/professional-scripted-product-demos-with-gsap-with-claude-32bf
### U17. Screencast-birinchi + yengil motion qatlam (YANGI)
- Tavsif: ADVIDS tahlili (100 UI video, 2026): screencast asosli videolar 22/60 (Q1) dan 25/40 (aprel-avgust) ga o'sgan, motion-grafika 41 dan 19 ga tushgan. Ya'ni haqiqiy ekran + kursor/zoom/callout.
- Prompt: "Haqiqiy ilova ekran yozuvi asos; ustiga: kursor yo'li, bosishda zoom 1.15x, bitta callout, javob to'g'ri bo'lganda galochka. Ortiqcha 3D yo'q."
- Moslash: Voilà! dars/seriya ekrani, Go Topic so'z plitalari ekrani — ekran yozuvi mavjud bo'lsa. Statistika kuzatuv ma'lumoti (metodologiya tekshirilmagan).
- Manba: https://advids.co/blog/ui-animation-motion-design-trends
### U16. Remotion + Claude Code (agent skills) (YANGI)
- Tavsif: Remotion rasmiy hujjatlarida Claude Code uchun "Agent Skills" bor: Claude React kodini yozadi, Remotion MP4 render qiladi; Studio'da ko'rib, CLI'da render.
- Moslash: bizda render `office/build.sh` (HTML/GSAP). Almashtirish shart emas; faqat skill qoidalaridagi tuzilmani (kompozitsiya, frame-asosli animatsiya) `motion.js` bilan solishtirish. Hyperframes (HTML/GSAP) bizning yo'nalishga yaqin.
- Manba: https://www.remotion.dev/docs/ai/claude-code , https://www.remotion.dev/docs/ai/coding-agents (qidiruv natijasi, ichi to'liq o'qilmadi)
### U18. Kinetik tipografiya: o'qilish va jilovlanish (YANGI)
- Tavsif: 2026 yo'nalishi — "look-at-me" emas, maqsadli harakat: ierarxiyani ochsin, tez tugasin, ma'noni kechiktirmasin. Tushunish animatsiya vaqtiga bog'liq bo'lmasin (statik kadrda ham o'qilsin). Musiqa urg'usi bilan sinxron.
- Qoida: bitta so'z - bitta urg'u; so'z to'liq ko'rinib ≥0.5 s turadi; Hangul/fransuz diakritika kesilmasin (xavfsiz zona 12%).
- Manba: https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/ , https://www.capcut.com/features/how-to-make-kinetic-typography-capcut-workflow (vendor bloglari, yo'nalish uchun)
### U14. Bitta uzluksiz kadr: tugma -> chat -> pleyer -> logo, loop yopiladi
- Tavsif: kesishsiz "take"; har morf ~0.8 s eased; pill -> spinner -> galochka -> yozish nuqtalari -> bubble; oxirida tugma logoga aylanib birinchi kadrga qaytadi. 1 palitra, 1 aksent, bouncy/zarra/glow taqiqi.
- Moslash: Vivi/Hori chat pufagi -> galochka -> olov hisoblagichi -> logo. Faqat tuzilma; matn/rang o'zimizniki.
- Manba: https://youmind.com/video-prompts/product-launch-motion-template-11604
### U15. Prompt kutubxonalari (kuzatuv, o'qilmagan)
- YouMind, AutoAE, Taskade: https://youmind.com/video-prompts/motion-design-system-prompt-12035 , https://www.taskade.com/prompts/design/motion-design-prompt . Spring boshlang'ich: stiffness 170/damping 26 yoki 300/25; tugma bosilishi scale ≈0.97, 150-200 ms.
### U9. Modal kinetik tipografiya (akademik)
- Harf konturidan 2-3 tebranish rejimi bilan davriy harakat; shakl o'zgarmaydi. Moslash: Hangul "rank up"; `motion.js` da SVG path ni 2-3 sine bilan bukish. Manba: https://arxiv.org/abs/2609.38325 (kod/litsenziya tekshirilmagan — faqat g'oya)
### U10. Hook formulalari (0-3 s)
- 40-50% tomoshabin 3 s da qaror qiladi; kontraryan da'vo, xato ogohlantirishi, ro'yxat teaser; 10-14 so'z. Prompt: "0-3 s sarlavha+problem; 3-5 s va'da; o'rtada isbot ekran; oxirida 5 s CTA." Manba: aniq URL yo'q (ehtiyotkorlik).
### U11. GSAP qoidalari AI-agentlar uchun
- transform/opacity, prefers-reduced-motion, tween kill. `motion.js` da tekshirish — hali qilinmagan. Manba: https://webflow.com/blog/animating-with-claude-and-gsap
### U12. Tekstura, qo'lda nuqson
- Grain 4-8%, biroz overshoot; haddan tashqari polish ishonchsiz. Manba: https://lummi.ai/blog/animation-trends-2026
### U1, U3-U8 (qisqa)
- U1 sahna rejasi (0-2 bildirishnoma; 4-9 dars; 9-12 olov 364->365; 12-15 maskot+logo; 3D tilt 8-12°): https://advids.co/blog/ui-animation-motion-design-trends
- U3 so'zlar 0.12 s oraliqda niqobdan ko'tariladi, asosiy so'z nur bilan: https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/
- U4 HTML->video Playwright+FFmpeg: https://developers.heygen.com/motion-graphics.md
- U5 GSAP kirish 0.35-0.5 s power3.out, oraliq 0.06-0.12 s: https://uxplanet.org/want-to-create-animations-with-claude-code-try-these-5-github-repositories-8f5c5bb24908
- U6 mute-birinchi, 1080x1920 H.264: https://autoae.online/blog/how-to-make-a-mobile-app-launch-video-without-after-effects
- U7 logo mikro-harakat: https://www.renderforest.com/blog/logo-animation-trends
- U8 brauzerda bitta prompt eskiz (sifat past): https://dev.to/whitefoxx/skip-remotion-setup-generate-videos-in-browser-with-just-a-prompt-4pnl

## Kuzatuv
- prompt-motion.com yozuvlari `office/prompts_new.json` ga tushsa qo'shiladi. Vendor bloglari yo'nalish uchun, isbot emas; U9/U10 manbalari kuchsiz.
- Mualliflik: prompt/usul o'zimizniki qilib qayta yoziladi; litsenziya noaniq bo'lsa so'zma-so'z nusxa olinmaydi.
