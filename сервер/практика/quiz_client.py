import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 5000))

question = client.recv(1024).decode()

print("Вопрос:", question)

answer = input("Ваш ответ: ")

client.send(answer.encode())

result = client.recv(1024).decode()

print("Сервер:", result)

client.close()