"""YouTube tokenini izohlarni o'qish va javob yozish ruxsati bilan olish (kompyuterda bir marta ishga tushiriladi).

1) pip install google-auth-oauthlib
2) Google Cloud Console'dan OAuth "Desktop app" client_secret.json faylini shu papkaga qo'ying
   (shorts-agent uchun ishlatganingiz bilan bir xil bo'lishi mumkin).
3) python get_yt_token.py client_secret.json
4) Brauzerda KANAL akkauntini tanlang (Bilarmidingiz yoki apex_wealths) va ruxsat bering.
5) Chiqqan qiymatni inbox-agent Secrets'ga qo'ying: YT_REFRESH_TOKEN (yoki ..._APEX).

Eslatma: force-ssl video yuklashni ham o'z ichiga oladi, shuning uchun shu tokenni shorts-agent'da ham ishlatsa bo'ladi.
"""
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]

path = sys.argv[1] if len(sys.argv) > 1 else "client_secret.json"
creds = InstalledAppFlow.from_client_secrets_file(path, SCOPES).run_local_server(port=0, prompt="consent")
print("\nYT_REFRESH_TOKEN =", creds.refresh_token)
