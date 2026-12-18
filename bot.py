import telebot
import time
import threading

TOKEN = '9276962782:AAF2mMuNAEOMx-juD-QPlaIv1RLL8C1tw0g'
CHANNEL_ID = '@mlbb_guides_ru'

bot = telebot.TeleBot(TOKEN)

posts = [
    'Тест 1: приветствие и опрос...',
    'Тест 2: тир-лист...',
    'Тест 3: гайд по герою...',
]

def auto_post():
    while True:
        for post in posts:
            try:
                bot.send_message(CHANNEL_ID, post)
            except Exception as e:
                print(e)
            time.sleep(3000000)  # для теста, потом поставь 43200

threading.Thread(target=auto_post, daemon=True).start()
bot.polling()
