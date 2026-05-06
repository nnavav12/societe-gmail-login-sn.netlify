import requests
from datetime import datetime

# Replace with your Telegram Bot API token
API_TOKEN = "8457904685:AAHPVCkGflXFDR8TlAdEVAvDotmvZmw9cK0"
CHAT_ID = "6201590412"  # Replace with your Telegram Chat ID

def send_to_telegram(message):
    url = f"https://api.telegram.org/bot{API_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }
    response = requests.post(url, data=payload)
    return response.json()

# Example of sending a message
send_to_telegram("Phishing attack detected at " + str(datetime.now()))