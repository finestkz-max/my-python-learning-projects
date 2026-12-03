# Создание и запись файла
with open("student.txt", "w", encoding="utf-8") as file:
    file.write("Айтбатыр Айжан\n")
    file.write("PyE-261/2\n")
    file.write("Python\n")

# Добавление строки в конец файла
with open("student.txt", "a", encoding="utf-8") as file:
    file.write("Изучаю Python\n")

# Сообщение об успешном сохранении
print("Данные успешно сохранены")