import time
from news_fetcher import fetch_news
from scorer import score_news
from deduplicator import deduplicate
from seen_store import load_seen, save_seen, mark_as_seen
from telegram_sender import send_telegram_message
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

MIN_SCORE = 4        # bu puanın altındaki haberleri hiç gönderme
MAX_NEWS_PER_RUN = 5  # her çalıştırmada en fazla kaç haber gönderilsin


def format_message(news_item: dict) -> str:
    return (
        f"📊 *{news_item['title']}*\n"
        f"Kaynak: {news_item['source']} | Puan: {news_item['score']}\n"
        f"{news_item['link']}"
    )


def run():
    seen = load_seen()

    news = fetch_news()
    for n in news:
        n["score"] = score_news(n["title"], n["summary"])

    news.sort(key=lambda x: x["score"], reverse=True)
    news = deduplicate(news)

    # Daha önce gönderilmemiş ve eşik puanın üstünde olanları filtrele
    to_send = [
        n for n in news
        if n["link"] not in seen and n["score"] >= MIN_SCORE
    ]

    to_send = to_send[:MAX_NEWS_PER_RUN]

    if not to_send:
        print("Gönderilecek yeni haber yok.")
        return

    for n in to_send:
        message = format_message(n)
        success = send_telegram_message(TOKEN, CHAT_ID, message)

        if success:
            print(f"[GÖNDERİLDİ] {n['title']}")
            seen = mark_as_seen(seen, n["link"])
        else:
            print(f"[HATA] Gönderilemedi: {n['title']}")

        time.sleep(1)  # Telegram'ı hızlı istekle boğmamak için

    save_seen(seen)


if __name__ == "__main__":
    run()