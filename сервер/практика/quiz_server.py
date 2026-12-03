import socket
import random

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 5000))
server.listen(1)

questions = {
    "Столица Франции?": "Париж",
    "Сколько будет 2 + 2?": "4",
    "Какой язык мы сейчас изучаем?": "Python",
    "Сколько дней в неделе?": "7",
    "Как называется спутник Земли?": "Луна"
}

print("Сервер викторины запущен")

while True:
    conn, addr = server.accept()

    question = random.choice(list(questions.keys()))

    conn.send(question.encode())

    answer = conn.recv(1024).decode()

    correct_answer = questions[question]

    if answer.lower() == correct_answer.lower():
        result = "Верно!"
    else:
        result = "Неверно! Правильный ответ: " + correct_answer

    conn.send(result.encode())

    conn.close()