import requests


def send_telegram_message(token: str, chat_id: str, text: str) -> bool:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown",
    }
    try:
        response = requests.post(url, data=payload, timeout=10)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"[HATA] Telegram mesajı gönderilemedi: {e}")
        if hasattr(e, "response") and e.response is not None:
            print(f"[HATA] Telegram cevabı: {e.response.text}")
        return False