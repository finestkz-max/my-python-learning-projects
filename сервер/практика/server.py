import socket
from datetime import datetime

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 12345))
server.listen(1)

print("Сервер запущен")

while True:
    conn, addr = server.accept()

    message = conn.recv(1024).decode()

    if message == "time":
        answer = datetime.now().strftime("%H:%M:%S")

    elif message == "date":
        answer = datetime.now().strftime("%Y-%m-%d")

    elif message == "hello":
        answer = "Hello, client!"

    elif message == "exit":
        answer = "До свидания!"

    else:
        answer = "Неизвестная команда"

    conn.send(answer.encode())

    conn.close()