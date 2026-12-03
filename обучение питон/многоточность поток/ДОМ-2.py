import threading
import queue
import time

requests = queue.Queue()
local_data = threading.local()

result = {}
lock = threading.Lock()

start = time.time()


def specialist(name):
    local_data.count = 0

    while True:
        request = requests.get()

        if request is None:
            with lock:
                result[name] = local_data.count

            requests.task_done()
            break

        print(f"{name} обработал заявку №{request}")
        local_data.count += 1
        time.sleep(0.5)

        requests.task_done()


threads = []

for i in range(1, 5):
    t = threading.Thread(target=specialist, args=(f"Специалист {i}",))
    threads.append(t)
    t.start()

for i in range(1, 13):
    requests.put(i)

for i in range(4):
    requests.put(None)

requests.join()

for t in threads:
    t.join()

end = time.time()

print("\nВсе заявки обработаны.")
print(f"Время выполнения: {end - start:.2f} секунд")

print("\nСтатистика специалистов:")
for name, count in result.items():
    print(f"{name} обработал {count} заявок")