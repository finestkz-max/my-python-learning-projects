# Функция, которая возвращает лямбда-функцию
def multiply(n):
    return lambda x: x * n

# Ввод числа
number = 15

# Создаем функции
double = multiply(2)
triple = multiply(3)

# Вывод результатов
print("Удвоенное значение", number, "=", double(number))
print("Утроенное значение", number, "=", triple(number))