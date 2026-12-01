# Texnik hisobot (2026-12-01)

Kod o'zgartirilmadi: tuzatuvchi `office.yml` ni tahrirlamoqchi bo'ldi, ruxsat tizimi rad etdi. Tuzatish quyida taklif sifatida turibdi.

## Muammolar
1. **Kanal statistikasi (shorts-agent)**: kod xatosi yo'q. GitHub `schedule` kechikdi va 11-30 kunini tashlab yubordi. Yechim: qo'lda bir marta ishga tushirish. Kechikish takrorlansa, cron'ni band soatdan uzoqroqqa (`:07`, `:23`) siljitish.
2. **Kunlik xulosa (inbox-agent)**: "hech qachon ishlamagan" noto'g'ri signal. 3 ta run muvaffaqiyatli o'tgan (11-28, 11-29). `schedule` kechikmoqda, 11-30 da ishlamadi. Yechim: qo'lda ishga tushirish, monitor kutish oynasini kengaytirish.
3. **Tuzatuvchi ❌**: haqiqiy xato emas. Oxirgi 6 run "skipped" (`conclusion == 'failure'` sharti bajarilmagan). Monitor skipped'ni xato deb sanamasligi kerak.
4. **Joylangan postni o'chirish ❌**: Telegram post allaqachon o'chirilgan. Instagram `Unsupported delete request` qaytardi (API ruxsat bermaydi). Kod to'g'ri. Instagram postni ilovadan qo'lda o'chirish kerak.
5. **Ofis (video bo'limi), 2 xato**:
   - **A (asosiy)**: `non-human actor: github-actions. Add bot to allowed_bots`. `.github/workflows/office.yml` dagi 6 ta `claude-code-action@v1` qadamida `allowed_bots` yo'q. Taklif: har qadamda `github_token:` dan keyin `allowed_bots: "github-actions,github-actions[bot]"` qo'shish (`repair.yml`, `research.yml`, `studio.yml`, `task.yml` da bor). **Bajarilmadi, ruxsat kerak.**
   - **B**: 11-30 10:35 da Claude 581 ms da yiqildi (xarajat 0). Ehtimol `CLAUDE_CODE_OAUTH_TOKEN` yaroqsiz yoki obuna limiti tugagan. Tasdiqlanmagan. Yechim: `claude setup-token` bilan tokenni yangilash va limitni tekshirish.

## Xulosa
Haqiqiy tuzatish kerak: `office.yml` da `allowed_bots` (A) va OAuth token (B). Qolganlari GitHub cron kechikishi yoki monitorning noto'g'ri signali.
