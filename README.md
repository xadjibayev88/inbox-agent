# inbox-agent

Barcha akkauntlarga kelgan xabarlarni bitta agent boshqaradi. U GitHub Actions'da har 15 daqiqada bepul ishlaydi. Repo **public** bo'lishi kerak (private repolarda bepul daqiqalar cheklangan). Obunachilarning xabarlari va holat fayllari `BRAIN_KEY` bilan shifrlanib saqlanadi, shuning uchun ularni hech kim o'qiy olmaydi.

| Manba | Nima qiladi |
|---|---|
| Telegram bot (shaxsiy) | Egasining buyruqlari: `/vazifa`, `/qoida`, `/holat`, `/xulosa` yoki oddiy matn. Begonalarga javob beradi |
| Telegram guruh / kanal izohlari | Faqat botga qaratilgan xabarlarga javob beradi (reply, @mention, kanal postiga izoh) |
| YouTube izohlar | Bilarmidingiz va apex_wealths |
| Instagram izoh va Direct | h6yotiy, apex_wealths, apextrader_uz |

Har bir xabarni bepul modellar zanjiri saralaydi: Gemini → Groq → Cerebras → Mistral → OpenRouter → NVIDIA → SambaNova. Bittasi limitga yetsa, keyingisiga o'tadi. Keyin kod qat'iy filtrlarni qo'llaydi (`inbox/brain.py: guard`):
- spam va haqoratga javob berilmaydi;
- hamkorlik va shikoyat egasiga yuboriladi;
- trading akkauntida savdo maslahati bloklanadi;
- javobda havola yoki raqam bo'lsa, javob yuborilmaydi;
- har ishga tushishda ko'pi bilan 40 ta javob, bir odamga kuniga ko'pi bilan 3 ta javob.

Birinchi ishga tushishda eski xabarlarga javob berilmaydi, faqat shundan keyin kelganlariga beriladi.

**Miya:** `brain/rules.md` da qoidalar turadi, egasi botga `/qoida ...` deb yozib yangisini qo'shadi. `brain/log.jsonl.enc` barcha xabar va javoblarning 30 kunlik shifrlangan jurnali.

**Topshiriqlar:** egasi botga ish yozsa, `task.yml` Claude Code agentini ishga tushiradi va natija Telegram'ga keladi. Faqat shu qism Claude obunasi limitidan sarflaydi.

**Kunlik xulosa:** har kuni 21:13 da (Toshkent vaqti) Telegram'ga keladi.

## O'rnatish

### 1. Yangi bot
@BotFather → `/newbot` → token oling. Keyin `/setprivacy` → botni tanlang → **Disable**, shunda bot guruhdagi xabarlarni ko'radi.
Alohida bot kerak: getUpdates bitta token bilan faqat bitta joyda ishlaydi.
Botni guruh yoki kanalning muhokama guruhiga qo'shing.

### 2. Telegram ID
@userinfobot ga yozing va raqamingizni oling.

### 3. Secrets
Settings → Secrets and variables → Actions:

| Secret | Qayerdan |
|---|---|
| `BRAIN_KEY` | **Majburiy.** O'zingiz o'ylab topgan uzun parol (kamida 30 belgi). Jurnal va holat shu parol bilan shifrlanadi. Yo'qotsangiz, eski jurnal o'qilmay qoladi, lekin agent ishlashda davom etadi |
| `INBOX_BOT_TOKEN` | 1-qadam |
| `TELEGRAM_OWNER_ID` | 2-qadam |
| `GEMINI_API_KEY`, `GROQ_API_KEY`, `CEREBRAS_API_KEY`, `MISTRAL_API_KEY`, `OPENROUTER_API_KEY`, `NVIDIA_API_KEY`, `SAMBANOVA_API_KEY` | shorts-agent'dagi bilan bir xil (bittasi ham yetadi, qancha ko'p bo'lsa shuncha ishonchli) |
| `KIMI_API_KEY` | platform.moonshot.ai (ixtiyoriy, pullik — faqat bepullar ishlamasa ishlatiladi) |
| `CLAUDE_CODE_OAUTH_TOKEN` | `/vazifa` uchun (`claude setup-token`) |
| `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` (+ `_APEX`) | 4-qadam |
| `IG_TOKEN_H6YOTIY`, `IG_TOKEN_APEXWEALTHS`, `IG_TOKEN_APEXTRADER` | Instagram tokenlari (5-qadam) |

Qaysi secret bo'lmasa, o'sha manba o'tkazib yuboriladi va qolganlari ishlayveradi.

### 4. YouTube (bir marta, kompyuterda)
Eski tokenlarda faqat video yuklash ruxsati bor. Izoh uchun yangisini oling:
```
pip install google-auth-oauthlib
python get_yt_token.py client_secret.json
```

### 5. Instagram
Token quyidagi ruxsatlar bilan olingan bo'lishi kerak:
- `instagram_business_manage_comments` — izohlar uchun;
- `instagram_business_manage_messages` — Direct uchun.

Direct ruxsati bo'lmasa, faqat izohlar ishlaydi. Agent bu holatda yiqilmaydi, faqat sizga xabar beradi.

### 6. Ishga tushirish
Actions → "Inbox (xabarlar)" → Run workflow. Shundan keyin u har 15 daqiqada o'zi ishlaydi.

## Test
```
python -m unittest discover -s tests -t .
```
