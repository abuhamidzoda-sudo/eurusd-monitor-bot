import os
import requests
import yfinance as yf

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
    if not response.json().get("ok"):
        raise RuntimeError("Telegram не принял сообщение")

def main():
    if not TOKEN or not CHAT_ID:
        raise RuntimeError("Не настроены секреты Telegram")

    data = yf.Ticker("EURUSD=X").history(
        period="5d",
        interval="15m"
    )

    if data.empty or len(data) < 50:
        raise RuntimeError("Не удалось получить достаточно котировок")

    close = data["Close"].dropna()

    ema50 = close.ewm(span=50, adjust=False).mean().iloc[-1]

    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss.replace(0, float("nan"))
    rsi = (100 - (100 / (1 + rs))).iloc[-1]

    price = close.iloc[-1]

    message = (
        "📊 EUR/USD — обзор рынка\n\n"
        f"Цена: {price:.5f}\n"
        f"EMA 50: {ema50:.5f}\n"
        f"RSI 14: {rsi:.2f}\n\n"
        "ℹ️ Информационный анализ, не сигнал для сделки."
    )

    send_message(message)

if __name__ == "__main__":
    main()
