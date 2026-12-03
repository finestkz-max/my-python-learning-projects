import socket
import os
import struct

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 12345))
server.listen(1)

print("Сервер запущен. Ждем клиента...")

conn, addr = server.accept()

file_path = os.path.join(os.path.dirname(__file__), "example.txt")

file_size = os.path.getsize(file_path)

# Отправляем размер файла
conn.sendall(struct.pack("!Q", file_size))

# Отправляем файл
with open(file_path, "rb") as file:
    while True:
        data = file.read(1024)

        if not data:
            break

        conn.sendall(data)

print("Файл отправлен.")
print("Размер файла:", file_size, "байт")

conn.close()
server.close()