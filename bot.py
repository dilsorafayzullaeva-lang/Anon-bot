import telebot
import os

# Берём токен и ID канала из переменных окружения
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda message: True)
def forward_to_channel(message):
    try:
        bot.send_message(CHANNEL_ID, f"💬 Анонимно:\n\n{message.text}")
    except Exception as e:
        print("Ошибка:", e)

print("Бот запущен...")
bot.polling(none_stop=True)