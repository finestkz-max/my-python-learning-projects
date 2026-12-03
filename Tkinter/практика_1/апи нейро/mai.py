from flask import Flask, render_template, request
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

token_api = os.getenv("GROQ_API_KEY")
client = Groq(api_key=token_api)

app = Flask(__name__)

ALLOWED_REASONING_EFFORTS = ("low", "medium", "high")


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    error_message = ""
    quest = ""
    selected_effort = "low"

    if request.method == "POST":
        quest = (request.form.get("quest") or "").strip()
        requested_effort = request.form.get("reasoning_effort", "low")
        if requested_effort in ALLOWED_REASONING_EFFORTS:
            selected_effort = requested_effort

        if not quest:
            error_message = "Пожалуйста, введите вопрос перед отправкой."
        else:
            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {"role": "user", "content": quest}
                    ],
                    reasoning_effort=selected_effort
                )

                answer = response.choices[0].message.content or ""

            except Exception as error:
                print("Ошибка:", error)
                error_message = "Не удалось получить ответ. Попробуй ещё раз."

    return render_template(
        "index.html",
        answer=answer,
        error_message=error_message,
        quest=quest,
        selected_effort=selected_effort,
    )


if __name__ == "__main__":
    app.run(debug=True)
