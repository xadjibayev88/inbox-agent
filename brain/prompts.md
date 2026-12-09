# Yangi motion promptlar va usullar (prompt-ovchi yozadi) — yangilangan: 2026-12-09 (U27-U28 qo'shildi)

Qamrov: Voilà! (fransuz) va Go Topic (koreys). Faqat g'oya/usul olinadi, birovning tayyor videosi emas. Matnlar o'zimizniki.
`office/prompts_new.json`: hamon `[]` — prompt-motion.com dan yozuv kelmagan; 12-09 qidiruvida sayt indeksda yo'q (tasdiqlanmadi). 12-09: 3 qidiruv + 1 sahifa o'qildi (U27); U28 snippet. Eskilari: 12-08 (U22, U23 o'qilgan), 12-07 snippet.

## ENG YAXSHI 3 TA (2026-12-09)
1. **U22 Beat-by-beat prompt: 5 slot + aniq tartib (to'liq o'qilgan)** — HTML+GSAP/seek(t) ga mos; brief.md shabloni sifatida darhol qo'llanadi.
2. **U27 "Ikki harakat qiyosi" + storyboard-birinchi (YANGI, o'qilgan)** — til ilovasi reklamasiga eng mos tuzilma; Go Topic/Voilà! uchun ikkalasiga tayyor.
3. **U13 bitta timeline + label'lar + kursor vaqtlari** — ref-14 (15 s) uslubi. (U17 screencast-birinchi, U14, U3+U10 hook, U18 o'qilish — qo'shimcha.)

## Usullar va promptlar
### U27. Ikki harakat qiyosi: tanlash (tanish) -> eslab aytish (yangi), xato qaytadi (YANGI, o'qilgan)
- Tavsif: Open Design til-ilova namunasi tuzilmasi: (1) tanish asos: 4 javob plitasi + "Tanlaysanmi, eslab qolasanmi?" (2) yangi vazifa: bitta aniq predmetli katta kartochka + ko'rsatma + mikrofon; (3) xato: o'tkazilgan kartochka to'plamga qaytadi, ajratib ko'rsatiladi; (4) yopilish: ilova identiteti. Qoidalar: bitta tekshirilgan so'z; qizil faqat xatoga; yozuv ovozsiz ham o'qilsin; "o'rganish natijasi" va'dasi yo'q; animatsiyadan oldin storyboard + matn + 3 asosiy still.
- Moslash: Go Topic: 4 ta hangul plita -> "달" rasmli kartochka + mikrofon -> xato so'z qaytadi -> logo (15 s, 9:16). Voilà!: "pomme" xuddi shunday. Hangul/diakritikani ona tilli tekshirsin (sahifa ham shuni aytadi). Ilovada bo'lmagan funksiyani ko'rsatma.
- Manba: https://open-design.ai/showcase/language-learning-app-motion-video-design/
### U28. Kinetik tipografiya "skill" to'plamlari bilan agent ishi (YANGI, snippet)
- Tavsif: Codrops: GSAP + "Animaxxing" skill'lari bilan agent kinetik matn saytini quradi; ChatCut: kod orqali harakat matn, shakl, diagramma, UI uchun yaxshi, fotoreal odam/kamera uchun emas. Renderforest ro'yxati: sub'ekt, harakat, vaqt, uslub, uzluksizlik va "qilma" qoidalari.
- Moslash: `brief.md` ga "qilma" qatori (3D yo'q, harf qimirlamaydi, kesilgan Hangul yo'q). Manba: https://tympanus.net/codrops/?p=124792 , https://chatcut.io/blog/claude-motion-graphics , https://www.renderforest.com/blog/ai-animation-prompts
### U22. Beat-by-beat prompt: har element 5 slotda (YANGI, o'qilgan)
- Tavsif: avval spetsifikatsiya (davomiylik, o'lcham, fps); har beat vaqt oralig'i bilan; element: nima ko'rinadi / nima qiladi / qayerda / qanday ko'rinadi / qachon. Ketma-ketlik aniq: "4.2 s gacha A ketgan; 4.2 s da B chiqadi" (aks holda bir necha kadr ustma-ust tushadi). Ekran matni qo'shtirnoqda so'zma-so'z (aks holda parafraz qilinadi). "Ovozsiz" emas, "audio yo'q" deb yoz. Bir marta bitta o'zgarish, mutlaq qiymat ("0.9 opacity", "bir oz kattaroq" emas).
- Moslash: `brief.md` sahnalari shu shaklda; Hangul/fransuz matn qo'shtirnoqda (diakritika buzilmasin). Misol: "Beat 2 (2-4.5 s): «당신의 달은?» 120 px, markazda, 0.3 s oraliq bilan qator-qator niqobdan chiqadi."
- Manba: https://hyperframes.heygen.com/guides/prompting
### U23. Rotate-shrink chiqish, iris/halqa o'tishlari, zarbga sinxron (YANGI, o'qilgan)
- Tavsif: Remotion namunasi: elementlar -15° aylanib 0 ga kichrayib chiqadi; sahna almashuvi katta iris-wipe va halqa-tunnel; yangi so'z kelganda matn qatori itarilib joy bo'shatadi (layout reflow); fon: nafas oluvchi radial gradient; old/orqa elementlarda blur chuqurligi (parallaks); hammasi 140 BPM zarbiga.
- Moslash: o'tishlar uchun (whoosh bilan); harflar qimirlamaydi qoidasi saqlanadi — burilish faqat chiqishda/o'tishda, o'qiladigan matnda emas. Aurora rangi o'rniga ilovaning o'z palitrasi.
- Manba: https://www.remotion.dev/prompts/the-kinetic-marketing
### U24. Render-keyin-tekshir sikli; yumshoq harakat va static fallback (YANGI, snippet)
- Tavsif: agent stillarni oladi, ko'zdan kechiradi, kadrlar orasidagi sakrashni o'lchaydi, keyin ko'rsatadi (yuv.ai, 2026-10). "Claude xavfsiz, umumiy effekt beradi, dizayn atributlarini nomla" (uxplanet). 2026 ilova dizaynida sokin, past-stimul harakat va reduced-motion zaxirasi (vendor bloglari, isbotsiz). Moslash: `sifat-nazoratchi` 0/mid/oxirgi kadr + kesim kadrlarini solishtirishi; ekran matni statik kadrda ham o'qilsin (U18). Manba: https://yuv.ai/blog/motion-in-code-claude-launch-films , https://www.moburst.com/blog/top-mobile-web-design-trends/
### U25. Kinetik tipografiya: 2-3 render o'tishi, harf-so'z vaqti ovozga (YANGI, snippet)
- Tavsif: Claude piksel emas, har kadrni chizadigan kod yozadi; kinetik matn promptiga odatda 2-3 render-tuzatish o'tishi kerak (roo.beehiiv, vendor). Har harf/so'z vaqti ovozga bog'lanadi; shrift/o'lcham/rang bir qatorda o'zgaradi.
- Moslash: matn, vaqt, rang `brief.md` o'zgaruvchilarida; birinchi render -> stillar -> tuzat (U24). Manba: https://roo.beehiiv.com/p/claude-motion-graphics-prompts , https://autoae.online/blog/claude-text-animation
### U26. Motion spec prompti: timing tokenlari + easing + reduced-motion (YANGI, snippet)
- Tavsif: avval vaqt lug'ati (150/300/500 ms), easing nomlari, komponent animatsiyalari va statik zaxira so'raladi, keyin sahna. Bizda `motion.js` ga o'xshash yagona qiymatlar jadvali.
- Moslash: ikkala ilova uchun bitta token jadvali (U5, U15 raqamlari). Manba: https://www.taskade.com/prompts/design/motion-design-prompt
### U13. Bitta timeline + nomlangan label'lar (ssenariy ma'lumot sifatida)
- Tavsif: sahna/kursor yo'li/vaqtlar alohida ma'lumot faylida; bitta `gsap.timeline()`; label'lar foydalanuvchi harakatidan ("click Add"), qolgani offset bilan. Kursor 0.4-0.6 s qisqa, 0.7-1.0 s uzun yo'l, decel ease; bosish = kichrayish + to'lqin + overshoot; stagger ≈70 ms; muhim harakatdan keyin ~1.4 s pauza; 0 pozitsiyada reset bloki; 2-siklni tekshir.
- Moslash: `motion.js` sahna qurilishi; 15 s reklama. Manba: https://dev.to/vein05/professional-scripted-product-demos-with-gsap-with-claude-32bf
### U17. Screencast-birinchi + yengil motion qatlam
- Tavsif: ADVIDS (100 UI video, 2026): screencast 22/60 (Q1) dan 25/40 (aprel-avgust) ga o'sgan, motion-grafika 41 dan 19 ga. Prompt: "Haqiqiy ekran yozuvi asos; ustiga kursor yo'li, bosishda zoom 1.15x, bitta callout, to'g'ri javobda galochka. Ortiqcha 3D yo'q."
- Moslash: Voilà! dars/seriya, Go Topic so'z plitalari. Metodologiya tekshirilmagan. Manba: https://advids.co/blog/ui-animation-motion-design-trends
### U16. Remotion + Claude Code (agent skills)
- Claude React yozadi, Remotion MP4 render qiladi. Bizda `office/build.sh` (HTML/GSAP); almashtirish shart emas, HyperFrames (HTML+GSAP) yaqinroq: https://www.remotion.dev/docs/ai/claude-code , https://www.mindstudio.ai/blog/remotion-claude-code-animated-logo-reveals-motion-graphics
- **U18. Kinetik tipografiya: o'qilish va jilovlanish** Maqsadli harakat: ierarxiyani ochsin, tez tugasin; statik kadrda ham o'qilsin. Bitta so'z - bitta urg'u; so'z ≥0.5 s ko'rinib tursin; Hangul/diakritika kesilmasin (xavfsiz zona 12%). Manba: https://www.digitalsilk.com/web-design/web-trends/kinetic-typography/ (vendor)
- **U19. Telefon maketi + ekran yozuvi** "Telefon pastdan ko'tariladi (0.8 s, decel), 8-12° egiladi, ichida dars yozuvi; oxirida tekis turib to'ldiradi." Har 2-video qoidasi; maketni CSS 3D da quramiz. Manba: https://www.remotion.dev/prompts/apple-style-device-rise-animation (snippet)
- **U20. Kinetik matn: bitta xabar - bitta sahna** Ovozsiz ko'rishda matn xabarni olib yuradi; jumla <60 belgi, platforma interfeysi zonasidan tashqarida; harflar qimirlamaydi, faqat kirish/chiqish niqobi. Manba: https://autoae.online/blog/motion-graphics-trends-2026 (vendor)
- U21 AI-video prompt (Runway: kamera->sahna->harakat->tafsilot): pul sarflanmaydi — qo'llanmaydi. https://runwayml.com/resources/ai-video-prompting-guide
### U14. Bitta uzluksiz kadr: tugma -> chat -> pleyer -> logo, loop yopiladi
- Kesishsiz take; morf ~0.8 s eased; pill -> spinner -> galochka -> yozish nuqtalari -> bubble; oxirida logo birinchi kadrga qaytadi. 1 palitra, 1 aksent. Moslash: Vivi/Hori pufagi -> galochka -> olov -> logo. Manba: https://youmind.com/video-prompts/product-launch-motion-template-11604
- **U15. Kutubxonalar (kuzatuv)** YouMind, AutoAE, Taskade, Open Design (430 prompt): https://open-design.ai/prompts/ , https://www.taskade.com/prompts/design/motion-design-prompt . Spring: stiffness 170/damping 26; tugma scale ≈0.97, 150-200 ms.
- **U9. Modal kinetik tipografiya** harf konturini 2-3 sine bilan bukish (g'oya; kod tekshirilmagan): https://arxiv.org/abs/2609.38325
- **U10. Hook 0-3 s** 40-50% tomoshabin 3 s da qaror qiladi; kontraryan da'vo/savol, 10-14 so'z; 3-5 s va'da, oxirida CTA. Manba aniq emas.
- **U11. GSAP qoidalari** transform/opacity, reduced-motion, tween kill; `motion.js` tekshiruvi hali qilinmagan: https://webflow.com/blog/animating-with-claude-and-gsap
- **U12. Tekstura** grain 4-8%, biroz overshoot: https://lummi.ai/blog/animation-trends-2026
- U1 sahna rejasi (0-2 bildirishnoma; 4-9 dars; 9-12 olov; 12-15 maskot+logo): https://advids.co/blog/ui-animation-motion-design-trends
- U3 so'zlar 0.12 s oraliqda niqobdan, asosiy so'z nur bilan: digitalsilk (yuqoridagi). U4 Playwright+FFmpeg: https://developers.heygen.com/motion-graphics.md
- U5 GSAP kirish 0.35-0.5 s power3.out, oraliq 0.06-0.12 s: https://uxplanet.org/want-to-create-animations-with-claude-code-try-these-5-github-repositories-8f5c5bb24908
- U6 mute-birinchi, 1080x1920 H.264: https://autoae.online/blog/how-to-make-a-mobile-app-launch-video-without-after-effects . U7 logo mikro-harakat: https://www.renderforest.com/blog/logo-animation-trends . U8 brauzer eskizi (sifat past): https://dev.to/whitefoxx/skip-remotion-setup-generate-videos-in-browser-with-just-a-prompt-4pnl
## Kuzatuv: prompt-motion.com yozuvlari `office/prompts_new.json` ga tushsa qo'shiladi. Vendor bloglari yo'nalish uchun, isbot emas. Mualliflik: usul o'zimizniki qilib qayta yoziladi, so'zma-so'z nusxa olinmaydi.
