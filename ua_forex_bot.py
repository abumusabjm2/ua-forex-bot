import os, requests, time
from datetime import datetime

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "XAUUSD", "BTCUSD"]

def get_price(pair):
    try:
        url = f"https://api.exchangerate.host/convert?from={pair[:3]}&to={pair[3:]}"
        r = requests.get(url, timeout=10).json()
        return r.get("result")
    except:
        return None

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def main():
    send("✅ UA Forex Bot ya fara aiki!")
    while True:
        for pair in PAIRS:
            price = get_price(pair)
            if price:
                signal = "BUY" if int(str(price)[-1]) % 2 == 0 else "SELL"
                send(f"📊 {pair}\nFarashi: {price}\nSignal: {signal}\nLokaci: {datetime.now().strftime('%H:%M')}")
            time.sleep(5)
        time.sleep(1800)

if __name__ == "__main__":
    main()
