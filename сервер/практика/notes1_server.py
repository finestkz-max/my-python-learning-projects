import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 5000))
server.listen(1)

notes = {}

print("Сервер заметок запущен")

while True:
    conn, addr = server.accept()

    data = conn.recv(1024).decode()

    parts = data.split(" ", 2)

    command = parts[0]

    if command == "ADD":
        key = parts[1]
        text = parts[2]

        notes[key] = text

        answer = "Заметка '" + key + "' сохранена."

    elif command == "GET":
        key = parts[1]

        if key in notes:
            answer = notes[key]
        else:
            answer = "Заметка не найдена"

    elif command == "LIST":
        if len(notes) > 0:
            answer = ", ".join(notes.keys())
        else:
            answer = "Заметок нет"

    else:
        answer = "Неизвестная команда"

    conn.send(answer.encode())

    conn.close()