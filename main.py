
import os
import requests
import telebot
from datetime import datetime, timezone
from urllib.parse import urlparse, parse_qs

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@AvorelProxy"

SOURCE = "https://raw.githubusercontent.com/tgmtproxy/telegram-mtproto-proxy-list/main/proxies.txt"

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    response = requests.get(SOURCE, timeout=30)
    response.raise_for_status()

    proxies = []

    for line in response.text.splitlines():
        url = line.strip()

        if not url.startswith("https://t.me/proxy?"):
            continue

        params = parse_qs(urlparse(url).query)

        if all(params.get(key) for key in ("server", "port", "secret")):
            proxies.append(url)

    proxies = list(dict.fromkeys(proxies))

    if not proxies:
        raise RuntimeError("No valid MTProto proxies found")

    slot = int(datetime.now(timezone.utc).timestamp() // 1800)
    proxy = proxies[slot % len(proxies)]

    bot = telebot.TeleBot(TOKEN)

    message = (
        "────────────────\n\n"
        "Best For : Telegram Access\n"
        "Security : Secure Connection\n"
        "Status   : Stable and Reliable\n"
        "Traffic  : Unlimited Access\n"
        f'Connect to proxy : <a href="{proxy}">پروکسی</a>\n\n'
        "@AvorelProxy"
    )

    bot.send_message(
        CHANNEL,
        message,
        parse_mode="HTML",
        disable_web_page_preview=True
    )

    print(f"Published successfully. Available proxies: {len(proxies)}")

if __name__ == "__main__":
    main()

