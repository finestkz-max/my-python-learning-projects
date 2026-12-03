import socket
import struct

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 12345))

# Получаем размер файла
size_data = b""

while len(size_data) < 8:
    data = client.recv(8 - len(size_data))

    if not data:
        break

    size_data += data

file_size = struct.unpack("!Q", size_data)[0]

# Получаем сам файл
with open("received.txt", "wb") as file:
    received = 0

    while received < file_size:
        data = client.recv(1024)

        if not data:
            break

        file.write(data)
        received += len(data)

print("Файл получен.")
print("Размер:", file_size, "байт")

client.close()