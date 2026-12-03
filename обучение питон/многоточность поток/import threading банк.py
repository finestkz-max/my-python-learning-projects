import threading

class BankAccount:
    def __init__(self):
        self.balance = 1000
        self.lock = threading.Lock()

    def deposit(self, amount):
        with self.lock:
            self.balance += amount
            print(f"Пополнение +{amount}. Баланс: {self.balance}")

    def withdraw(self, amount):
        with self.lock:
            self.balance -= amount
            print(f"Снятие -{amount}. Баланс: {self.balance}")


account = BankAccount()
threads = []

for i in range(5):
    t = threading.Thread(target=account.deposit, args=(100,))
    threads.append(t)
    t.start()

for i in range(5):
    t = threading.Thread(target=account.withdraw, args=(50,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Итоговый баланс:", account.balance)