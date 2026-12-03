import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 5000))
server.listen(1)

print("Сервер запущен. Ждем клиента...")

conn, addr = server.accept()

text = conn.recv(1024).decode()

print("Получен текст:", text)

symbols = len(text)

words = len(text.split())

upper_text = text.upper()

answer = "[Символов: " + str(symbols) + " | Слов: " + str(words) + "]\n"
answer = answer + upper_text

conn.send(answer.encode())

conn.close()
server.close()




