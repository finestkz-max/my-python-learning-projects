# 1. Лямбда-функция: добавить 15 к числу
add_15 = lambda x: x + 15

print(add_15(10))   # Output: 25


# 2. Лямбда-функция: умножение двух чисел
multiply = lambda x, y: x * y

print(multiply(12, 4))   # Output: 48


# 3. Фильтрация списка чисел
numbers = [78, 2, 13, 46, 5, 61, 74, 81, 94, 10]

# Четные числа
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

# Нечетные числа
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

# Вывод
print("Список целых чисел:")
print(numbers)

print("Список четных чисел:")
print(even_numbers)

print("Список нечетных чисел:")
print(odd_numbers)