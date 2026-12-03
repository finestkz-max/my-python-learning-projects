import pickle

# 1. Список сотрудников
employees = [
    {"fio": "Иванов Иван Иванович", "age": 35, "position": "Менеджер"},
    {"fio": "Петров Петр Петрович", "age": 28, "position": "Программист"},
    {"fio": "Сидоров Сергей Сергеевич", "age": 42, "position": "Бухгалтер"},
    {"fio": "Ахметова Алия Ерлановна", "age": 31, "position": "Дизайнер"},
    {"fio": "Ким Руслан Викторович", "age": 25, "position": "Тестировщик"}
]

# 2. Сохранение данных в файл
with open("employees.pkl", "wb") as file:
    pickle.dump(employees, file)

print("Данные сохранены.")

# 3. Чтение данных из файла
with open("employees.pkl", "rb") as file:
    loaded_employees = pickle.load(file)

# 4. Вывод сотрудников старше 30 лет
print("\nСотрудники старше 30 лет:")

for employee in loaded_employees:
    if employee["age"] > 30:
        print(
            f"{employee['fio']} - "
            f"{employee['age']} лет - "
            f"{employee['position']}"
        )