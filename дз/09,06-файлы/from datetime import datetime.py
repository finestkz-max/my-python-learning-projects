from datetime import datetime

def add_message():
    msg = input("Сообщение: ")
    with open("journal.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%d.%m.%Y %H:%M:%S} - {msg}\n")

def show_messages():
    with open("journal.txt", "r", encoding="utf-8") as f:
        messages = f.readlines()  # список сообщений
        print(*messages, sep="")

def clear_file():
    open("journal.txt", "w", encoding="utf-8").close()
    print("Файл очищен")

while True:
    print("\n1. Добавить\n2. Показать\n3. Очистить\n4. Выход")
    choice = input("Выбор: ")

    if choice == "1":
        add_message()
    elif choice == "2":
        show_messages()
    elif choice == "3":
        clear_file()
    elif choice == "4":
        break