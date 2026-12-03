import csv

# 1. Список товаров
products = [
    {"name": "Ноутбук", "price": 350000},
    {"name": "Мышь", "price": 12000},
    {"name": "Клавиатура", "price": 25000}
]

# 2. Запись данных в файл products.csv
with open("products.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["name", "price"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()  # Заголовки столбцов
    writer.writerows(products)

# 3. Добавление нового товара
new_product = {"name": "Монитор", "price": 95000}

with open("products.csv", "a", newline="", encoding="utf-8") as file:
    fieldnames = ["name", "price"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writerow(new_product)

# 4. Чтение файла и вывод информации
with open("products.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(f"{row['name']} - {row['price']} тг")