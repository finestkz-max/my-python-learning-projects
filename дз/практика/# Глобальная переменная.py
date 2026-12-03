# Глобальная переменная
school_name = "Школа №25"


# Функция с локальной переменной
def show_info():

    teacher_name = "Айжан"

    print("Название школы:", school_name)
    print("Имя учителя:", teacher_name)


# Функция изменения глобальной переменной
def change_school():

    global school_name
    school_name = "Лицей №10"

    print("Новое название школы:", school_name)


# Вызов функций
show_info()

print()

change_school()

print()

show_info()