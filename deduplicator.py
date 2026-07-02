from difflib import SequenceMatcher


def _similarity(a: str, b: str) -> float:
    """İki metin arasında 0-1 arası benzerlik oranı döner."""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def deduplicate(news_list: list, threshold: float = 0.6) -> list:
    """
    Başlığı birbirine çok benzeyen haberleri eler, sadece en yüksek
    puanlı olanı (veya ilk görüleni, sıralamaya göre) bırakır.

    news_list zaten puana göre büyükten küçüğe sıralı geldiği için,
    ilk gördüğümüz versiyon otomatik olarak "en iyi" versiyon oluyor.
    """
    unique_news = []

    for item in news_list:
        is_duplicate = False
        for existing in unique_news:
            if _similarity(item["title"], existing["title"]) >= threshold:
                is_duplicate = True
                break

        if not is_duplicate:
            unique_news.append(item)

    return unique_news