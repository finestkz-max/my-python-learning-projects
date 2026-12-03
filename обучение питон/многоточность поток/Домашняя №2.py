import threading
import random
import time

max_threads = 0


def visitor(number):
    work_time = random.randint(2, 6)
    print(f"Посетитель {number} пришел.")
    time.sleep(work_time)
    print(f"Посетитель {number} ушел.")


threads = []

for i in range(1, 11):
    t = threading.Thread(target=visitor, args=(i,))
    threads.append(t)
    t.start()

while True:
    active = threading.enumerate()

    print("Активные потоки:")
    for t in active:
        print("-", t.name)

    if len(active) > max_threads:
        max_threads = len(active)

    if len(active) == 1:
        break

    time.sleep(0.5)

for t in threads:
    t.join()

print("\nВсего создано потоков:", len(threads))
print("Завершилось потоков:", len(threads))
print("Активных потоков осталось:", threading.active_count())
print("Максимум одновременно работающих потоков:", max_threads)