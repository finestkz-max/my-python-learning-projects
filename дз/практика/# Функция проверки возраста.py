# Функция проверки возраста
def check_age(age):

    # Проверка корректности возраста
    if age < 1 or age > 120:
        print("Некорректный возраст")
        return

    # Определение категории
    if age < 18:
        print("Ребенок")
    elif age < 60:
        print("Взрослый")
    else:
        print("Пенсионер")


# Проверка функции
check_age(10)
check_age(25)
check_age(65)
check_age(150)