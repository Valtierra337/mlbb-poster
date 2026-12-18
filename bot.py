import telebot
import time
import threading

TOKEN = '9276962782:AAF2mMuNAEOMx-juD-QPlaIv1RLL8C1tw0g'
CHANNEL_ID = 'mlbb_guides_ru'

bot = telebot.TeleBot(TOKEN)

posts = [
    'Пост 1: приветствие и опрос...',
    'Пост 2: тир-лист...',
    'Пост 3: гайд по герою...',
]

def auto_post():
    while True:
        for post in posts:
            try:
                bot.send_message(CHANNEL_ID, post)
            except Exception as e:
                print(e)
            time.sleep(43200)  # каждые 12 часов

threading.Thread(target=auto_post, daemon=True).start()
bot.polling()
