import threading
import random
import time


def worker():
    time.sleep(random.randint(1, 5))


threads = []

for i in range(1, 9):
    t = threading.Thread(target=worker, name=f"Сотрудник {i}")
    threads.append(t)
    t.start()

for t in threads:
    print("Имя:", t.name)
    print("ID:", t.ident)
    print("Работает:", t.is_alive())
    print("Демон:", t.daemon)
    print()

for t in threads:
    t.join()

print("Количество завершивших работу потоков:", len(threads))
print("Количество активных потоков:", threading.active_count())