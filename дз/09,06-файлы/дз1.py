import csv

# Имя файла
filename = "students.csv"

# Ввод данных студентов
with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    while True:
        name = input("Введите имя студента: ")
        average = input("Введите средний балл: ")

        writer.writerow([name, average])

        answer = input("Добавить еще студента? (да/нет): ").lower()

        if answer != "да":
            break

# Вывод списка студентов
print("\nСписок студентов:")

with open(filename, "r", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(f"{row[0]} - {row[1]}")