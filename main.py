
import os
import requests

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    response = requests.post(
        url,
        data={"chat_id": CHAT_ID, "text": message},
        timeout=20
    )
    response.raise_for_status()
    result = response.json()
    if not result.get("ok"):
        raise RuntimeError("Telegram не принял сообщение")

def main():
    if not TOKEN or not CHAT_ID:
        raise RuntimeError("Не настроены секреты Telegram")

    send_message(
        "📊 EUR/USD Monitor\n"
        "Бот работает.\n"
        "Следующий этап — подключение рыночных данных."
    )

if __name__ == "__main__":
    main()
