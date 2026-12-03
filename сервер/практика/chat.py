import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 12345))
server.listen(1)

print("Сервер запущен. Ждем клиента...")

while True:
    conn, addr = server.accept()

    print("Клиент подключился")

    while True:
        message = conn.recv(1024).decode()

        if message == "exit":
            print("Клиент завершил чат")
            break

        print("Клиент написал:", message)

        if message.lower() == "привет":
            answer = "Привет!"

        elif message.lower() == "как дела":
            answer = "Всё хорошо!"

        elif message.lower() == "пока":
            answer = "До встречи!"

        else:
            answer = input("Введите ответ: ")

        conn.send(answer.encode())

    conn.close()

    print("Соединение закрыто")