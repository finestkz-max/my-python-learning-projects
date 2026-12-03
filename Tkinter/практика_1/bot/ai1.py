
import telebot
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

bot = telebot.TeleBot(os.getenv("TOKEN_BOT"))
token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)

user_effort = {}
levels = {"1": "low", "2": "medium", "3": "high"}


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет, я твой AI бот!\n\n"
        "Выбери уровень рассуждения:\n"
        "1 — Низкий\n2 — Средний\n3 — Высокий"
    )


@bot.message_handler(func=lambda message: message.text in ["1", "2", "3"])
def choose_level(message):
    user_effort[message.from_user.id] = levels[message.text]
    bot.send_message(message.chat.id, "Уровень выбран! Теперь задавай вопросы.")


@bot.message_handler(content_types=["text"])
def chat(message):
    text = message.text
    effort = user_effort.get(message.from_user.id, "low")

    try:
        bot.send_chat_action(message.chat.id, "typing")
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": text}],
            reasoning_effort=effort
        )
        answer = response.choices[0].message.content
        bot.send_message(message.chat.id, answer)

    except Exception as error:
        print("Ошибка:", error)
        bot.send_message(message.chat.id, "Не удалось получить ответ. Попробуй ещё раз.")


bot.infinity_polling()
