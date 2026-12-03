import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 5000))
server.listen(1)

print("Сервер запущен. Ждем клиента...")

conn, addr = server.accept()

data = conn.recv(1024).decode()

print("Получено:", data)

parts = data.split()

num1 = float(parts[0])
operator = parts[1]
num2 = float(parts[2])

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    result = "Неизвестный оператор"

answer = "Результат: " + str(result)

conn.send(answer.encode())

conn.close()
server.close()

