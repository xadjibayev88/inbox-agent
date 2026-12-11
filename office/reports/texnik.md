# Texnik hisobot

## 1. status-agent / Status joylash (9/9 yiqilgan)
- Holat: yiqilgan, kod to'g'ri (video yasaladi, joylashda yiqiladi).
- Sabab: Instagram API 401 / OAuthException 190 - IG_ACCESS_TOKEN bekor qilingan (parol o'zgargan yoki Facebook sessiyani yopgan).
- Qilindi: kodda o'zgartirish yo'q (kod xatosi emas).
- Egasi: Meta'dan yangi uzoq muddatli IG token olib, status-agent repo secret IG_ACCESS_TOKEN ni yangilasin (apex_wealths/Apex_Agent_Gemini tokenlari ishlayapti, ularniki bilan adashtirmang).

## 2. inbox-agent / Kunlik xulosa (hech qachon muvaffaqiyatli emas)
- Holat: yiqilgan, har run.
- Sabab: inbox/digest.py -> telegram.notify_owner: "Telegram sendMessage: Unauthorized" - INBOX_BOT_TOKEN secret yaroqsiz/bo'sh (BRAIN_KEY o'qish o'tgan).
- Qilindi: kodda o'zgartirish yo'q.
- Egasi: @BotFather'dan bot tokenini tekshirib (/token), inbox-agent secret INBOX_BOT_TOKEN ni yangilasin; inbox.yml ishlayotgan bo'lsa, o'sha workflow ishlatadigan secret nomi bilan solishtirsin.
