
import telebot
import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).with_name(".env")
load_dotenv(env_path)

token = os.getenv("TOKEN_BOT")

if not token:
    raise ValueError("Не найден токен в файле .env")

bot = telebot.TeleBot(token)


@bot.message_handler(commands=['start'])
def start_message(message):

    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)

    button_ai = telebot.types.KeyboardButton("AI")

    keyboard.add(button_ai)

    bot.reply_to(
        message,
        'Добро пожаловать в умного помощника! Пиши /help, чтобы получить список команд',
        reply_markup=keyboard
    )


@bot.message_handler(commands=['help'])
def help_message(message):
    bot.reply_to(message, 'Вот полный список команд')


@bot.message_handler(content_types=['text'])
def answer_txt(message):
    text = message.text.lower()

    if text == "привет":
        bot.reply_to(message, 'Привет, как дела?')

    elif text == "нормально":
        bot.reply_to(message, 'У меня отлично, что нового?')

    elif text == "как дела?":
        bot.reply_to(message, 'У меня отлично, что нового?')

    elif text == "ничего":
        bot.reply_to(message, 'Плохо')

    else:
        bot.reply_to(message, 'Я не знаю такую команду, используй /help')


bot.infinity_polling()
