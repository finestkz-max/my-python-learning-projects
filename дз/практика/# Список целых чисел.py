# Список целых чисел
numbers = [147, 241, 39, 5, 778, 18, 0, 10]

# Подсчет четных чисел
even_count = len(list(filter(lambda x: x % 2 == 0, numbers)))

# Подсчет нечетных чисел
odd_count = len(list(filter(lambda x: x % 2 != 0, numbers)))

# Вывод
print("Список целых чисел =", numbers)
print("Количество четных чисел:", even_count)
print("Количество нечетных чисел:", odd_count)