import os
import re
import json
import html
import telebot

TOKEN = os.getenv("BOT_TOKEN")
SOURCE_CHANNEL = -1006026224368
TARGET_CHANNEL = "@AvorelProxy"
STATE_FILE = "state.json"

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            state = json.load(f)
    else:
        state = {}

    state.setdefault("last_update_id", 0)
    state.setdefault("queue", [])
    state.setdefault("seen", [])

    return state


def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def extract_proxies(post):
    content = post.text or post.caption or ""

    pattern = r'(?:https://t\.me/proxy\?[^\s<>"\']+|tg://proxy\?[^\s<>"\']+)'

    return re.findall(pattern, content)


def main():
    state = load_state()

    # دریافت پیام‌های جدید کانال خصوصی
    bot.delete_webhook(drop_pending_updates=False)

    updates = bot.get_updates(
        offset=state["last_update_id"] + 1,
        limit=100,
        timeout=10,
        allowed_updates=["channel_post"]
    )

    for update in updates:
        state["last_update_id"] = max(
            state["last_update_id"],
            update.update_id
        )

        post = update.channel_post
print("UPDATE:", update.update_id)
print("POST EXISTS:", bool(post))
if post:
    print("SOURCE ID:", post.chat.id)
    print("TEXT:", post.text or post.caption)
        if post and post.chat.id == SOURCE_CHANNEL:
            for proxy in extract_proxies(post):
                proxy = proxy.rstrip(".,،؛")

                if proxy not in state["seen"]:
                    state["queue"].append(proxy)
                    state["seen"].append(proxy)

    # اگر صف خالی باشد
    if not state["queue"]:
        save_state(state)
        print("No proxies waiting")
        return

    # انتخاب اولین پروکسی صف
    proxy = state["queue"][0]

    if proxy.startswith("tg://"):
        proxy = "https://t.me/proxy?" + proxy.split("?", 1)[1]

    message = (
        "────────────────\n\n"
        "Best For : Telegram Access\n"
        "Security : Secure Connection\n"
        "Status   : Stable and Reliable\n"
        "Traffic  : Unlimited Access\n"
        f'Connect to proxy : <a href="{html.escape(proxy, quote=True)}">پروکسی</a>\n\n'
        "@AvorelProxy"
    )

    # انتشار در کانال عمومی
    bot.send_message(
        TARGET_CHANNEL,
        message,
        parse_mode="HTML",
        disable_web_page_preview=True
    )

    # حذف پروکسی منتشرشده از صف
    state["queue"].pop(0)
    save_state(state)

    print("Published successfully")


if __name__ == "__main__":
    main()


