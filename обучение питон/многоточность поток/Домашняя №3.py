import threading
import random
import logging
import time
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(threadName)s - %(message)s"
)

success = 0
errors = 0
lock = threading.Lock()

start = time.time()


def worker():
    global success, errors

    for i in range(5):
        logging.info(f"Начало обработки задачи {i + 1}")
        time.sleep(0.5)

        if random.random() < 0.2:
            logging.error(f"Ошибка в задаче {i + 1}")
            with lock:
                errors += 1
        else:
            logging.info(f"Задача {i + 1} выполнена")
            with lock:
                success += 1


count = os.cpu_count() * 2

threads = []

for i in range(count):
    t = threading.Thread(target=worker, name=f"Поток-{i + 1}")
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()

print("\nКоличество потоков:", count)
print("Успешно выполнено задач:", success)
print("Ошибок:", errors)
print(f"Время выполнения: {end - start:.2f} секунд")