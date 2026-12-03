import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 5000))
server.listen(1)

print("Сервер запущен. Ждем клиента...")

conn, addr = server.accept()

print("Клиент подключился")

while True:
    data = conn.recv(1024).decode()

    if data == "exit":
        print("Клиент завершил чат")
        break

    print("Клиент:", data)

    answer = data.upper()

    conn.send(answer.encode())

conn.close()
server.close()

print("Сервер завершил работу")





