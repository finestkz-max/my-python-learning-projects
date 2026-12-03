import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect(("localhost", 5000))

    text = input("Введите сообщение: ")

    client.send(text.encode())

    answer = client.recv(1024).decode()

    print("Сервер:", answer)

except socket.error:
    print("Ошибка соединения с сервером")

finally:
    client.close()