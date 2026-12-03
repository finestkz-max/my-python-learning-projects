import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 12345))

command = input("Введите команду: ")

client.send(command.encode())

answer = client.recv(1024).decode()

print("Ответ сервера:", answer)

client.close()