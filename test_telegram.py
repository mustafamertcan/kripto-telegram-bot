from dotenv import load_dotenv
import os
from telegram_sender import send_telegram_message

load_dotenv()

token = os.getenv("TELEGRAM_BOT_TOKEN")
chat_id = os.getenv("TELEGRAM_CHAT_ID")

success = send_telegram_message(token, chat_id, "🚀 Test mesajı! Bot çalışıyor.")

if success:
    print("Mesaj başarıyla gönderildi, Telegram'ı kontrol et.")
else:
    print("Bir hata oluştu, yukarıdaki HATA mesajına bak.")