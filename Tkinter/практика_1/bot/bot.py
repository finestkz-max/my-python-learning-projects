
import telebot
import os
from dotenv import load_dotenv
from pathlib import Path
from g4f import Client

# Загружаем токен из файла .env
env_path = Path(__file__).with_name(".env")
load_dotenv(env_path)

token = os.getenv("TOKEN_BOT")

if not token:
    raise ValueError("Не найден токен в файле .env")

# Создаём бота и AI-клиента
bot = telebot.TeleBot(token)
client = Client()


# Главное меню
@bot.message_handler(commands=['start'])
def start_message(message):

    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)

    button1 = telebot.types.KeyboardButton("Отправить фото")
    button2 = telebot.types.KeyboardButton("Список команд")
    button3 = telebot.types.KeyboardButton("AI-помощник")

    keyboard.add(button1, button2, button3)

    bot.send_message(
        message.chat.id,
        "Добро пожаловать в умного помощника! Выбери действие:",
        reply_markup=keyboard
    )


# Список команд
@bot.message_handler(commands=['help'])
def help_message(message):
    bot.reply_to(
        message,
        "Список команд:\n/start - Главное меню\n/help - Помощь"
    )


# Обработка кнопок и сообщений
@bot.message_handler(content_types=['text'])
def answer_txt(message):

    text = message.text.lower()

    if text == "отправить фото":

        bot.send_message(message.chat.id, "Отправь мне фотографию!")

    elif text == "список команд":

        help_message(message)

    elif text == "ai-помощник":

        msg = bot.send_message(
            message.chat.id,
            "Напиши свой вопрос для AI-помощника:"
        )

        bot.register_next_step_handler(msg, ai_answer)

    else:
        bot.reply_to(
            message,
            "Я не знаю такую команду. Используй /help"
        )


# Ответ искусственного интеллекта
def ai_answer(message):

    try:
        bot.send_chat_action(message.chat.id, "typing")

        response = client.chat.completions.create(
            model="auto",
            messages=[
                {
                    "role": "user",
                    "content": message.text
                }
            ],
            web_search=False
        )

        answer = response.choices[0].message.content

        bot.reply_to(message, answer)

    except Exception as error:
        print("Ошибка AI:", error)
        bot.reply_to(
            message,
            "Не удалось получить ответ. Попробуй ещё раз."
        )


# Запуск бота
bot.infinity_polling()
