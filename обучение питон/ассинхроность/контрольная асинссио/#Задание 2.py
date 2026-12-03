#Задание 2. Общий ресурс и Lock


import threading

balance = 1000

lock = threading.Lock()


def withdraw(amount, thread_number):
    global balance

    with lock:
        if balance >= amount:
            balance -= amount

            print(
                f"Поток {thread_number} снял {amount}"
            )

        else:
            print(
                f"Поток {thread_number}: Недостаточно средств"
            )


threads = []

for i in range(1, 6):
    thread = threading.Thread(
        target=withdraw,
        args=(300, i)
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


print(f"\nНачальный баланс: 1000")
print(f"Итоговый баланс: {balance}")