class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # приватный атрибут

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Счёт пополнен на {amount}. Баланс: {self.__balance}")
        else:
            print("Ошибка: сумма должна быть положительной.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Ошибка: сумма должна быть положительной.")
        elif amount > self.__balance:
            print("Ошибка: недостаточно средств на счёте.")
        else:
            self.__balance -= amount
            print(f"Снято {amount}. Остаток: {self.__balance}")

    def show_balance(self):
        print(f"Баланс: {self.__balance}")


# Создание объекта
account = BankAccount("Айжан", 1000)

# Проверка работы методов
account.show_balance()

account.deposit(500)
account.withdraw(300)

account.withdraw(2000)  # ошибка: недостаточно средств
account.deposit(-100)   # ошибка: отрицательная сумма

account.show_balance()