import threading
import queue
import random
import time

orders = queue.Queue()


def cook():
    for i in range(10):
        dish = random.randint(100, 999)
        print(f"Повар приготовил блюдо №{dish}")
        orders.put(dish)
        time.sleep(0.5)


def waiter(name):
    while True:
        dish = orders.get()
        if dish is None:
            orders.task_done()
            break

        print(f"{name} выдал блюдо №{dish}")
        time.sleep(1)
        orders.task_done()


cook_thread = threading.Thread(target=cook)

waiter1 = threading.Thread(target=waiter, args=("Официант 1",))
waiter2 = threading.Thread(target=waiter, args=("Официант 2",))

cook_thread.start()
waiter1.start()
waiter2.start()

cook_thread.join()

orders.put(None)
orders.put(None)

orders.join()

waiter1.join()
waiter2.join()

print("Все блюда приготовлены и выданы посетителям.")