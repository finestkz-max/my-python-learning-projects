# Функция для вывода чека
def print_receipt(products):

    total = 0

    print("ЧЕК")
    print("-" * 25)

    for product in products:
        name, quantity, price = product

        cost = quantity * price
        total += cost

        print(f"{name} | {quantity} шт. | {price} тг | {cost} тг")

    print("-" * 25)
    print("Общая стоимость:", total, "тг")


# Список товаров
products = [
    ("Хлеб", 2, 250),
    ("Молоко", 1, 500),
    ("Сок", 3, 700)
]

# Вызов функции
print_receipt(products)