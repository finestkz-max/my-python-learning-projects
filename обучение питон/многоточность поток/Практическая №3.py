import threading
import logging
import random
import time

logging.basicConfig(
    level=logging.INFO,
    format="%(threadName)s - %(message)s"
)


def order():
    logging.info("Начало обработки заказа")
    time.sleep(1)

    if random.random() < 0.25:
        logging.error("Ошибка при обработке заказа")
    else:
        logging.info("Заказ успешно обработан")


threads = []

for i in range(1, 7):
    t = threading.Thread(target=order, name=f"Заказ {i}")
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Все заказы обработаны.")