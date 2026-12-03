import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()


def thread1():
    with lock1:
        print("Поток 1 получил lock1")
        time.sleep(1)

        with lock2:
            print("Поток 1 получил lock2")


def thread2():
    with lock2:
        print("Поток 2 получил lock2")
        time.sleep(1)

        with lock1:
            print("Поток 2 получил lock1")


t1 = threading.Thread(target=thread1)
t2 = threading.Thread(target=thread2)

t1.start()
t2.start()

t1.join(timeout=2)
t2.join(timeout=2)

if t1.is_alive() or t2.is_alive():
    print("Обнаружен deadlock.")


#Исправленная версия

import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()


def worker(name):
    with lock1:
        print(f"{name} получил lock1")
        time.sleep(1)

        with lock2:
            print(f"{name} получил lock2")


t1 = threading.Thread(target=worker, args=("Поток 1",))
t2 = threading.Thread(target=worker, args=("Поток 2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Программа завершилась без deadlock.")

#Исправленная программа работает правильно, потому что оба потока получают
#блокировки в одном порядке. Поэтому взаимная блокировка не возникает.