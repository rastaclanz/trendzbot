import os
import time
import requests

# Ambil variabel dari Railway
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
GNEWS_API_KEY = os.getenv("GNEWS_API_KEY")

# URL dasar API
GNEWS_URL = "https://gnews.io/api/v4/top-headlines"

def get_trending_news():
    params = {
        "token": GNEWS_API_KEY,
        "lang": "id",
        "country": "id",
        "max": 5
    }
    try:
        response = requests.get(GNEWS_URL, params=params)
        data = response.json()
        return data.get("articles", [])
    except Exception as e:
        print(f"Error ambil berita: {e}")
        return []

def send_to_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"Error kirim ke Telegram: {e}")

def main():
    sent_titles = set()
    while True:
        news_list = get_trending_news()
        for news in news_list:
            title = news.get("title", "Tanpa Judul")
            url = news.get("url", "")
            if title not in sent_titles:
                message = f"<b>{title}</b>\n{url}"
                send_to_telegram(message)
                sent_titles.add(title)
                time.sleep(2)  # jeda antar berita biar rapi
        time.sleep(300)  # cek tiap 5 menit

if __name__ == "__main__":
    main()
