# Функция ввода данных пользователя
def input_user():

    name = input("Введите имя: ")
    age = int(input("Введите возраст: "))

    return name, age


# Функция проверки возраста
def is_adult(age):

    if age >= 18:
        return True
    else:
        return False


# Функция вывода информации
def print_user(name, age):

    print("\nИнформация о пользователе:")
    print("Имя:", name)
    print("Возраст:", age)

    if is_adult(age):
        print("Добро пожаловать!")
    else:
        print("Доступ ограничен")


# Основная программа
name, age = input_user()

print_user(name, age)