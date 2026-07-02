import re

# Sadece gerçekten piyasa hareket ettiren, kesin terimler.
# Genel/belirsiz kelimeler (government, response, attacks vs.) BİLEREK çıkarıldı,
# çünkü bunlar suç haberlerinde de sıkça geçip yanlış yüksek puan veriyordu.
HIGH_IMPACT = [
    "sec approves", "sec rejects", "etf approval", "etf approved",
    "hacked", "exploit", "exploited", "rug pull",
    "files for bankruptcy", "bankruptcy", "lawsuit filed",
    "interest rate", "rate cut", "rate hike", "federal reserve",
    "fed chair", "halving", "liquidations", "crashes", "plunges",
    "all-time high", "ath",
]

MEDIUM_IMPACT = [
    "partnership", "listing", "delisting", "launches", "adoption",
    "institutional", "acquires", "acquisition", "ipo", "nasdaq listing",
    "stablecoin", "regulation", "sec probe", "investigation",
]

KEY_ENTITIES = [
    "bitcoin", "ethereum", "binance", "coinbase", "blackrock",
    "microstrategy", "tether", "solana", "ripple", "xrp",
]

# Fiyat hareketi kalıpları: "$60K", "$1.2B", "%15 düştü" gibi ifadeler
# gerçek piyasa hareketinin en güvenilir işaretidir.
PRICE_PATTERN = re.compile(r"\$\d+([.,]\d+)?[kmb]?\b", re.IGNORECASE)
PERCENT_PATTERN = re.compile(r"\b\d{1,3}%\b")


def score_news(title: str, summary: str) -> int:
    text = (title + " " + summary).lower()
    score = 0

    for phrase in HIGH_IMPACT:
        if phrase in text:
            score += 3

    for phrase in MEDIUM_IMPACT:
        if phrase in text:
            score += 1

    for word in KEY_ENTITIES:
        if word in text:
            score += 1

    # Fiyat/yüzde geçen haberler genelde gerçekten piyasa hareketiyle ilgili
    if PRICE_PATTERN.search(text):
        score += 2
    if PERCENT_PATTERN.search(text):
        score += 1

    return score