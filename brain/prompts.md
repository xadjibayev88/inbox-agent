# Yangi motion promptlar va usullar (prompt-ovchi yozadi) — yangilangan: 2026-12-07 (U19-U21 qo'shildi)

Qamrov: Voilà! (fransuz) va Go Topic (koreys) reklama videolari. Faqat g'oya/usul olinadi, birovning tayyor videosi emas. Matnlar o'zimizniki.
`office/prompts_new.json`: yana bo'sh `[]` — prompt-motion.com dan yangi yozuv kelmagan.
2026-12-07: 4 qidiruv (Claude+GSAP/Remotion, kinetik tipografiya, app promo mockup, AI video prompt tuzilmasi); faqat qidiruv natijasi/snippet o'qildi, sahifalar to'liq ochilmadi.

## ENG YAXSHI 3 TA (2026-12-07, tartib o'zgarmadi)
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
- Tavsif: Remotion rasmiy hujjatlarida (12-07: ham Claude+GSAP, ham Remotion yo'li tasdiqlandi; HyperFrames = HTML+GSAP, bizga yaqin: https://www.mindstudio.ai/blog/remotion-claude-code-animated-logo-reveals-motion-graphics)  Claude Code uchun "Agent Skills" bor: Claude React kodini yozadi, Remotion MP4 render qiladi; Studio'da ko'rib, CLI'da render.
- Moslash: bizda render `office/build.sh` (HTML/GSAP). Almashtirish shart emas; faqat skill qoidalaridagi tuzilmani (kompozitsiya, frame-asosli animatsiya) `motion.js` bilan solishtirish. Hyperframes (HTML/GSAP) bizning yo'nalishga yaqin.
- Manba: https://www.remotion.dev/docs/ai/claude-code , https://www.remotion.dev/docs/ai/coding-agents (qidiruv natijasi, ichi to'liq o'qilmadi)
### U18. Kinetik tipografiya: o'qilish va jilovlanish (YANGI)
- Tavsif: 2026 yo'nalishi — "look-at-me" emas, maqsadli harakat: ierarxiyani ochsin, tez tugasin, ma'noni kechiktirmasin. Tushunish animatsiya vaqtiga bog'liq bo'lmasin (statik kadrda ham o'qilsin). Musiqa urg'usi bilan sinxron.
- Qoida: bitta so'z - bitta urg'u; so'z to'liq ko'rinib ≥0.5 s turadi; Hangul/fransuz diakritika kesilmasin (xavfsiz zona 12%).
- Manba: https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/ , https://www.capcut.com/features/how-to-make-kinetic-typography-capcut-workflow (vendor bloglari, yo'nalish uchun)
### U19. Harakatlanuvchi telefon maketi + ekran yozuvi (YANGI, 2026-12-07)
- Tavsif: Instagram/TikTok teaserlarida telefon egilib UI ni ochadi yoki ekran yozuvi aylanuvchi qobiq ichiga tushadi; Remotion promptida "keynote uslubida telefon pastdan ko'tariladi". Prompt: "Telefon pastdan ko'tariladi (0.8 s, decel), 8-12 deg egiladi, ichida dars ekrani yozuvi; oxirida tekis turib to'ldiradi." Moslash: har 2-video qoidasi (memory.md) — Go Topic so'z plitalari ekrani. Maketni CSS 3D da o'zimiz quramiz.
- Manba: https://www.remotion.dev/prompts/apple-style-device-rise-animation , https://www.ls.graphics/blog/animated-vs-static-mockups-which-to-choose-for-an-app-presentation (snippet; past ishonch)
### U20. Kinetik matn: bitta xabar - bitta sahna (YANGI)
- Tavsif: ovozsiz ko'rishda matn xabarni olib yuradi; sahnaga bitta xabar, qisqa jumla (<60 belgi), platforma interfeysi zonasidan tashqarida; effekt xabardan ko'p seziladigan bo'lsa ortiqcha. Moslash: ilmoq "Oyingni top" + katta Hangul; harflar qimirlamaydi (memory.md qoidasi) - faqat kirish/chiqish niqobi.
- Manba: https://autoae.online/blog/motion-graphics-trends-2026 , https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/ (vendor, raqamlar tekshirilmagan)
### U21. AI-video prompt tuzilmasi: kamera -> sahna -> harakat -> tafsilot (YANGI)
- Tavsif: Runway shabloni [Camera] + [Scene] + [Action] + [Details]; kamera harakati so'z bilan emas, qisqa referens klip bilan berilsa barqarorroq (Kling Motion Control, HackerNoon). Moslash: bizda AI-video yo'q (HTML render); faqat Vivi/Hori fon kadrlari kerak bo'lsa. Pul sarflanmaydi - hozir qo'llanmaydi.
- Manba: https://runwayml.com/resources/ai-video-prompting-guide , https://hackernoon.com/stop-writing-camera-moves-into-your-ai-video-prompts-film-them-instead (snippet)
### U14. Bitta uzluksiz kadr: tugma -> chat -> pleyer -> logo, loop yopiladi
- Tavsif: kesishsiz "take"; har morf ~0.8 s eased; pill -> spinner -> galochka -> yozish nuqtalari -> bubble; oxirida tugma logoga aylanib birinchi kadrga qaytadi. 1 palitra, 1 aksent, bouncy/zarra/glow taqiqi.
- Moslash: Vivi/Hori chat pufagi -> galochka -> olov hisoblagichi -> logo. Faqat tuzilma; matn/rang o'zimizniki.
- Manba: https://youmind.com/video-prompts/product-launch-motion-template-11604
- **U15. Prompt kutubxonalari (kuzatuv, o'qilmagan)** YouMind, AutoAE, Taskade: https://youmind.com/video-prompts/motion-design-system-prompt-12035 , https://www.taskade.com/prompts/design/motion-design-prompt . Spring boshlang'ich: stiffness 170/damping 26 yoki 300/25; tugma bosilishi scale ≈0.97, 150-200 ms.
- **U9. Modal kinetik tipografiya (akademik)** Harf konturidan 2-3 tebranish rejimi bilan davriy harakat; shakl o'zgarmaydi. Moslash: Hangul "rank up"; `motion.js` da SVG path ni 2-3 sine bilan bukish. Manba: https://arxiv.org/abs/2609.38325 (kod/litsenziya tekshirilmagan — faqat g'oya)
- **U10. Hook formulalari (0-3 s)** 40-50% tomoshabin 3 s da qaror qiladi; kontraryan da'vo, xato ogohlantirishi, ro'yxat teaser; 10-14 so'z. Prompt: "0-3 s sarlavha+problem; 3-5 s va'da; o'rtada isbot ekran; oxirida 5 s CTA." Manba: aniq URL yo'q (ehtiyotkorlik).
- **U11. GSAP qoidalari AI-agentlar uchun** transform/opacity, prefers-reduced-motion, tween kill. `motion.js` da tekshirish — hali qilinmagan. Manba: https://webflow.com/blog/animating-with-claude-and-gsap
- **U12. Tekstura, qo'lda nuqson** Grain 4-8%, biroz overshoot; haddan tashqari polish ishonchsiz. Manba: https://lummi.ai/blog/animation-trends-2026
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
