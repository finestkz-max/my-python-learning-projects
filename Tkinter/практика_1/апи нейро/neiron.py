
from dotenv import load_dotenv
from groq import Groq
import telebot
import os

load_dotenv()

token_api = os.getenv("GROQ_API_KEY")
token_bot = os.getenv("TOKEN_BOT")

client = Groq(api_key=token_api)
bot = telebot.TeleBot(token_bot)


@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я AI-помощник. Задай мне вопрос!")


@bot.message_handler(content_types=['text'])
def answer(message):
    try:
        bot.send_chat_action(message.chat.id, "typing")

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": message.text}
            ],
            reasoning_effort="low"
        )

        answer = response.choices[0].message.content
        bot.reply_to(message, answer)

    except Exception as error:
        print("Ошибка:", error)
        bot.reply_to(message, "Не удалось получить ответ. Попробуй ещё раз.")


bot.infinity_polling()
