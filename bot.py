import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = "8714210969:AAESNvrPdzsy1rUvfy9EF62IpyZXz4Tn6zI"
GAME_URL = "https://block-tg-bot.netlify.app/"  

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(
        "🎮 Играть в Block Blast",
        web_app=WebAppInfo(url=GAME_URL)
    ))
    bot.send_message(
        message.chat.id,
        "👾 Нажми кнопку и играй прямо в Telegram!",
        reply_markup=markup
    )

if __name__ == "__main__":
    print("Бот запущен!")
    bot.infinity_polling()