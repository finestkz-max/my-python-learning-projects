# Функция для суммы чисел
def sum_numbers(*args):
    print("Сумма чисел:", sum(args))


# Функция для вывода информации
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


# Вызов функции sum_numbers
sum_numbers(10, 20, 30, 40)

print()

# Вызов функции print_info
print_info(name="Tom", age=25, city="Astana")