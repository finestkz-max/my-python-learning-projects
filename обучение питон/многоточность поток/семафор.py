import threading
import time
import random

printer = threading.Semaphore(2)

def print_document(name):
    print(f"{name} ожидает свободный принтер")

    with printer:
        print(f"{name} начал печать")
        time.sleep(random.randint(1, 3))
        print(f"{name} закончил печать")


threads = []

for i in range(1, 11):
    t = threading.Thread(target=print_document, args=(f"Сотрудник {i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()