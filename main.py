
import os
import telebot

bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))

updates = bot.get_updates(limit=100, timeout=10)

for update in updates:
    if update.channel_post:
        print("CHANNEL ID:", update.channel_post.chat.id)
        print("CHANNEL NAME:", update.channel_post.chat.title)
        print("MESSAGE:", update.channel_post.text)


