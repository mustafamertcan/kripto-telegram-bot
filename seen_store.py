import json
import os

SEEN_FILE = "seen_news.json"


def load_seen() -> set:
    """
    Daha önce gönderilmiş haberlerin link listesini diskten okur.
    Dosya yoksa (ilk çalıştırma) boş bir set döner.
    """
    if not os.path.exists(SEEN_FILE):
        return set()

    with open(SEEN_FILE, "r", encoding="utf-8") as f:
        try:
            return set(json.load(f))
        except json.JSONDecodeError:
            # Dosya bozuksa (örn. yarıda kesilmiş yazma) sıfırdan başla
            return set()


def save_seen(seen: set) -> None:
    """Gönderilen haberlerin linkini diske yazar."""
    with open(SEEN_FILE, "w", encoding="utf-8") as f:
        json.dump(list(seen), f, ensure_ascii=False, indent=2)


def mark_as_seen(seen: set, link: str) -> set:
    """Yeni bir linki 'görüldü' olarak işaretler, güncel seti döner."""
    seen.add(link)
    return seen
