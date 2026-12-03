import socket
from datetime import datetime
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 5000))
server.listen(1)

print("Сервер логирования запущен")

while True:
    conn, addr = server.accept()

    try:
        data = conn.recv(1024).decode()

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ip = addr[0]
        port = addr[1]

        log = "[" + current_time + "] " + ip + ":" + str(port) + " -> " + data + "\n"

        file_path = os.path.join(os.path.dirname(__file__), "server_log.txt")

        with open(file_path, "a", encoding="utf-8") as file:
            file.write(log)

        conn.send("Сообщение записано в лог".encode())

    except socket.error:
        print("Ошибка соединения с клиентом")

    finally:
        conn.close()