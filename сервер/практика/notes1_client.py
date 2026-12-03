import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 5000))

command = input("Введите команду: ")

client.send(command.encode())

answer = client.recv(1024).decode()

print("Сервер:", answer)

client.close()