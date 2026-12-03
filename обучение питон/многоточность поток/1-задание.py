import threading
import time
import random


def worker(number):
    print(f"Поток {number} начал работу")

    time.sleep(random.randint(1, 3))

    print(f"Поток {number} завершил работу")


threads = []

for i in range(1, 6):
    t = threading.Thread(target=worker, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Все потоки завершили выполнение")

# были созданы 5 потоков
# Каждый поток выполнил свою работу независимо от остальных
# а главный поток дождался завершения всех потоков с помощью метода join()