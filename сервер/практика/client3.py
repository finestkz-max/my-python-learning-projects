import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 5000))

text = input("Введите текст: ")

client.send(text.encode())

answer = client.recv(1024).decode()

print("Ответ сервера:")
print(answer)

client.close()