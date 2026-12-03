#Задание 8. Работа сотрудников
import threading
import time
import random

def worker(name):
    print(f"{name} начал работу")
    time.sleep(random.randint(1, 5))
    print(f"{name} завершил работу")

threads = []

for i in range(1, 9):
    t = threading.Thread(target=worker, args=(f"Сотрудник-{i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Все сотрудники завершили работу.")

#Задание 9. Подсчет общего количества операций
import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter

    for i in range(10000):
        with lock:
            counter += 1

threads = []

for i in range(10):
    t = threading.Thread(target=increment)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Итоговое значение:", counter)


#Задание 10. Производитель — Потребитель
import threading
import queue
import random

q = queue.Queue()

def producer():
    for i in range(15):
        number = random.randint(1, 100)
        q.put(number)

def consumer():
    for i in range(15):
        number = q.get()
        print("Обработано значение:", number)
        q.task_done()

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()

t1.join()
q.join()
t2.join()

#Задание 11. Использование Semaphore
import threading
import time
import random

server = threading.Semaphore(3)

def user(name):
    print(f"{name} ожидает доступ")

    with server:
        print(f"{name} подключился к серверу")
        time.sleep(random.randint(1, 3))
        print(f"{name} завершил работу и освободил сервер")

threads = []

for i in range(1, 9):
    t = threading.Thread(target=user, args=(f"Пользователь {i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()