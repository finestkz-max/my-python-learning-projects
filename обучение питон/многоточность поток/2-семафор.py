import threading
import time
import random

parking = threading.Semaphore(3)


def car(name):
    print(f"{name} приехал на парковку.")

    with parking:
        print(f"{name} занял парковочное место.")
        time.sleep(random.randint(2, 5))
        print(f"{name} освободил парковочное место.")


threads = []

for i in range(1, 9):
    t = threading.Thread(target=car, args=(f"Автомобиль {i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()