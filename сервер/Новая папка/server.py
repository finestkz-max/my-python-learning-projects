import socket
import os
import struct

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 12345))
server.listen(1)

print("Файловый сервер запущен")

base_folder = os.path.dirname(__file__)

while True:
    conn, addr = server.accept()

    print("Клиент подключился")

    files = []

    for file_name in os.listdir(base_folder):
        file_path = os.path.join(base_folder, file_name)

        if os.path.isfile(file_path):
            if file_name != "server.py" and file_name != "client.py":
                files.append(file_name)

    file_list = "Доступные файлы:\n"

    for i, file_name in enumerate(files, 1):
        file_list += str(i) + ". " + file_name + "\n"

    file_list_data = file_list.encode()

    conn.sendall(struct.pack("!I", len(file_list_data)))
    conn.sendall(file_list_data)

    file_name = conn.recv(1024).decode()

    file_path = os.path.join(base_folder, file_name)

    if not os.path.isfile(file_path):
        conn.sendall(b"ERR")

        print("Файл не найден:", file_name)

        conn.close()
        continue

    conn.sendall(b"OK")

    file_size = os.path.getsize(file_path)

    conn.sendall(struct.pack("!Q", file_size))

    with open(file_path, "rb") as file:
        while True:
            data = file.read(1024)

            if not data:
                break

            conn.sendall(data)

    print("Файл отправлен:", file_name)
    print("Размер:", file_size, "байт")

    conn.close()