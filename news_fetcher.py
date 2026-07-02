import feedparser

# Kripto ağırlıklı kaynaklar
RSS_FEEDS = [
    "https://cointelegraph.com/rss",
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://news.bitcoin.com/feed",
    "https://decrypt.co/feed",
]


def fetch_news():
    """
    Tüm RSS kaynaklarından haberleri çeker.
    Her haber bir dict: title, link, summary, source, published
    """
    all_news = []

    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)

        # feedparser bir hata olsa bile exception fırlatmaz,
        # bunun yerine feed.bozo = True olur, kontrol edelim
        if feed.bozo:
            print(f"[UYARI] Feed okunamadı: {feed_url} -> {feed.bozo_exception}")
            continue

        source_name = feed.feed.get("title", feed_url)

        for entry in feed.entries:
            all_news.append({
                "title": entry.get("title", "Başlıksız"),
                "link": entry.get("link", ""),
                "summary": entry.get("summary", ""),
                "source": source_name,
                "published": entry.get("published", ""),
            })

    return all_news


if __name__ == "__main__":
    from scorer import score_news
    from deduplicator import deduplicate

    news = fetch_news()
    print(f"Toplam {len(news)} haber çekildi.\n")

    for n in news:
        n["score"] = score_news(n["title"], n["summary"])

    news.sort(key=lambda x: x["score"], reverse=True)

    news = deduplicate(news)
    print(f"Tekrarlar elendikten sonra {len(news)} haber kaldı.\n")

    print("En önemli 10 haber:\n")
    for n in news[:10]:
        print(f"[{n['score']} puan] ({n['source']}) {n['title']}")
        print(f"  {n['link']}\n")