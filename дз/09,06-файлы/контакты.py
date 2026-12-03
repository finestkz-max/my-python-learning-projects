def add_contact():
    name = input("Введите имя: ")
    phone = input("Введите телефон: ")

    with open("contacts.txt", "a", encoding="utf-8") as f:
        f.write(f"{name} - {phone}\n")

    print("Контакт сохранен.")


def show_contacts():
    with open("contacts.txt", "r", encoding="utf-8") as f:
        print("\nКонтакты:")
        print(f.read())


def find_contact():
    name = input("Введите имя для поиска: ")

    with open("contacts.txt", "r", encoding="utf-8") as f:
        contacts = f.readlines()

    found = False
    for contact in contacts:
        if name.lower() in contact.lower():
            print(contact.strip())
            found = True

    if not found:
        print("Контакт не найден.")


def delete_contact():
    name = input("Введите имя для удаления: ")

    with open("contacts.txt", "r", encoding="utf-8") as f:
        contacts = f.readlines()

    with open("contacts.txt", "w", encoding="utf-8") as f:
        for contact in contacts:
            if name.lower() not in contact.lower():
                f.write(contact)

    print("Контакт удален.")


while True:
    print("\n1. Добавить контакт")
    print("2. Показать все контакты")
    print("3. Найти контакт по имени")
    print("4. Удалить контакт")
    print("5. Выход")

    choice = input("Выберите пункт: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        show_contacts()
    elif choice == "3":
        find_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        break