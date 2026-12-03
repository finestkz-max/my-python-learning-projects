import threading
import time

start_event = threading.Event()

def worker(name):
    print(f"{name} ждёт запуска конвейера")
    start_event.wait()
    print(f"{name} приступил к работе")


threads = []

for i in range(1, 7):
    t = threading.Thread(target=worker, args=(f"Рабочий {i}",))
    threads.append(t)
    t.start()

print("Подготовка оборудования...")
time.sleep(5)

print("Производство запущено!")
start_event.set()

for t in threads:
    t.join()