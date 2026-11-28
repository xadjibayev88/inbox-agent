"""Fayl matnini Telegram'ga yuboradi: python -m inbox.send <chat_id> <fayl>  (task.yml ishlatadi)."""
import os
import sys

import requests


def main() -> int:
    chat_id, path = sys.argv[1], sys.argv[2]
    token = os.environ["INBOX_BOT_TOKEN"]
    text = open(path, encoding="utf-8").read().strip() if os.path.exists(path) else ""
    text = text or "Vazifa tugadi, lekin javob fayli bo'sh."
    for i in range(0, len(text), 3900):
        r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", timeout=30,
                          json={"chat_id": int(chat_id), "text": text[i:i + 3900]})
        r.raise_for_status()
    return 0


if __name__ == "__main__":
    sys.exit(main())
