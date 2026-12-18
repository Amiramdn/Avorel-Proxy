
import os
import requests
import telebot
from datetime import datetime

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@AvorelProxy"

bot = telebot.TeleBot(TOKEN)

SOURCES = [
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/tg.txt"
]

def get_proxies():
    proxies = []
    for url in SOURCES:
        try:
            response = requests.get(url, timeout=15)
            if response.ok:
                proxies.extend(response.text.splitlines())
        except Exception as e:
            print(e)
    return list(dict.fromkeys(
        p.strip() for p in proxies
        if p.strip().startswith("tg://")
    ))

def publish():
    proxies = get_proxies()
    if not proxies:
        print("No proxies found")
        return

    proxy = proxies[0]

    message = (
        "────────────────\n\n"
        "Best For : Telegram Access\n"
        "Security : Secure Connection\n"
        "Status   : Stable and Reliable\n"
        "Traffic  : Unlimited Access\n"
        f"Connect to proxy : {proxy}\n\n"
        "@AvorelProxy"
    )

    bot.send_message(CHANNEL, message)

if __name__ == "__main__":
    publish()
