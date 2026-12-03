import threading
import random
import time


def worker(name):
    print(f"{name} начал работу")
    time.sleep(random.randint(2, 5))
    print(f"{name} закончил работу")


threads = []

for i in range(1, 8):
    t = threading.Thread(target=worker, args=(f"Сотрудник {i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Рабочий день завершён.")