import os
import requests
from datetime import datetime, timezone

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message})

def main():
    if not TOKEN or not CHAT_ID:
        print("Не заданы TELEGRAM_TOKEN и CHAT_ID")
        return

    send_message(
        "📊 EUR/USD Monitor запущен.\n"
        "Это информационный мониторинг рынка, не сигналы для ставок."
    )

if __name__ == "__main__":
    main()
