
import os
import telebot
import requests

TOKEN = os.getenv("BOT_TOKEN")
SOURCE_CHANNEL = -1006026224368
TARGET_CHANNEL = "@AvorelProxy"

bot = telebot.TeleBot(TOKEN)

def main():
    updates = bot.get_updates(limit=100, timeout=10)

    proxies = []

    for update in updates:
        if update.channel_post:
            post = update.channel_post

            if post.chat.id == SOURCE_CHANNEL and post.text:
                for line in post.text.splitlines():
                    line = line.strip()
                    if line.startswith(("https://t.me/proxy?", "tg://proxy?")):
                        proxies.append(line)

    proxies = list(dict.fromkeys(proxies))

    if not proxies:
        raise RuntimeError("No proxy links found in source channel updates")

    proxy = proxies[0]

    if proxy.startswith("tg://"):
        proxy = "https://t.me/proxy?" + proxy.split("?", 1)[1]

    message = (
        "────────────────\n\n"
        "Best For : Telegram Access\n"
        "Security : Secure Connection\n"
        "Status   : Stable and Reliable\n"
        "Traffic  : Unlimited Access\n"
        f'<a href="{proxy}">Connect to proxy : پروکسی</a>\n\n'
        "@AvorelProxy"
    )

    bot.send_message(
        TARGET_CHANNEL,
        message,
        parse_mode="HTML",
        disable_web_page_preview=True
    )

    print("Published:", proxy)

if __name__ == "__main__":
    main()

