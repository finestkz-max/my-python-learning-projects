import threading

counter = 0
lock = threading.Lock()


def increment():
    global counter

    for _ in range(10000):
        with lock:
            counter += 1


threads = []

for i in range(10):
    t = threading.Thread(target=increment)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Итоговое значение счетчика:", counter)