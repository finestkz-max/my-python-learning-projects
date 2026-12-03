import math

# lambda-функции
add = lambda x, y: x + y
sub = lambda x, y: x - y
mul = lambda x, y: x * y
div = lambda x, y: x / y

while True:

    print("\n1-Сложение")
    print("2-Вычитание")
    print("3-Умножение")
    print("4-Деление")
    print("5-Факториал")
    print("0-Выход")

    choice = input("Выберите: ")

    if choice == "0":
        break

    elif choice in ["1", "2", "3", "4"]:

        a = float(input("Первое число: "))
        b = float(input("Второе число: "))

        if choice == "1":
            print("Ответ:", add(a, b))

        elif choice == "2":
            print("Ответ:", sub(a, b))

        elif choice == "3":
            print("Ответ:", mul(a, b))

        elif choice == "4":
            print("Ответ:", div(a, b))

    elif choice == "5":

        n = int(input("Введите число: "))
        print("Факториал:", math.factorial(n))