import socket
import struct
import os

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 12345))


def receive_all(size):
    data = b""

    while len(data) < size:
        part = client.recv(size - len(data))

        if not part:
            break

        data += part

    return data


# Получаем размер списка файлов
list_size_data = receive_all(4)

list_size = struct.unpack("!I", list_size_data)[0]

# Получаем список файлов
file_list_data = receive_all(list_size)

file_list = file_list_data.decode()

print(file_list)

# Просим пользователя выбрать файл
file_name = input("Выберите файл: ")

client.sendall(file_name.encode())

# Получаем статус
status = receive_all(3)

if status == b"ERR":
    print("ERROR: Файл не найден")

else:
    # Получаем размер файла
    file_size_data = receive_all(8)

    file_size = struct.unpack("!Q", file_size_data)[0]

    # Создаём папку downloads
    os.makedirs("downloads", exist_ok=True)

    file_path = os.path.join("downloads", file_name)

    print("Получение файла...")

    # Сохраняем файл в бинарном режиме
    with open(file_path, "wb") as file:
        received = 0

        while received < file_size:
            data = client.recv(1024)

            if not data:
                break

            file.write(data)

            received += len(data)

    print("Файл успешно сохранён в", file_path)
    print("Размер:", file_size, "байт")

client.close()