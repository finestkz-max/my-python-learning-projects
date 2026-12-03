import threading
import random
import time

warehouse = {
    "Ноутбук": 10,
    "Монитор": 15,
    "Клавиатура": 20
}

lock = threading.Lock()


def worker():
    product = random.choice(list(warehouse.keys()))

    with lock:
        if warehouse[product] > 0:
            warehouse[product] -= 1
            print(f"Продан товар: {product}")
        else:
            print(f"{product}: Товар отсутствует.")

    time.sleep(0.5)


threads = []

for i in range(6):
    t = threading.Thread(target=worker)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\nИтоговый склад:")
for product, count in warehouse.items():
    print(product, "-", count)