import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 12345))

print("Подключение к серверу установлено")

while True:
    message = input("Введите сообщение: ")

    client.send(message.encode())

    if message == "exit":
        break

    answer = client.recv(1024).decode()

    print("Сервер:", answer)

client.close()

print("Соединение закрыто")