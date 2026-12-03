import csv

# 1. Список студентов
students = [
    ["Иван", 18],
    ["Мария", 19],
    ["Алексей", 20]
]

# 2. Запись данных в файл students.csv
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# 3. Добавление нового студента
new_student = ["Екатерина", 21]

with open("students.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(new_student)

# 4. Чтение данных из файла и вывод на экран
with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(f"{row[0]} - {row[1]} лет")