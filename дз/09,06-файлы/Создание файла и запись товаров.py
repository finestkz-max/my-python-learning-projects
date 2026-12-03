# Создание файла и запись товаров
with open("products.txt", "w", encoding="utf-8") as file:
    file.write("Ноутбук\n")
    file.write("Мышь\n")
    file.write("Клавиатура\n")
    file.write("Монитор\n")
    file.write("Принтер\n")

# Чтение файла построчно
with open("products.txt", "r", encoding="utf-8") as file:
    products = file.readlines()

# Вывод товаров с нумерацией
for i, product in enumerate(products, start=1):
    print(f"{i}. {product.strip()}")

# Подсчет количества строк
print(f"\nКоличество строк в файле: {len(products)}")