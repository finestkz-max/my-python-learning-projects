import threading
import random
import time
import os


def read_file():
    time.sleep(random.uniform(0.5, 2))


cores = os.cpu_count()
threads_count = cores * 2

start = time.time()

threads = []

for i in range(threads_count):
    t = threading.Thread(target=read_file)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()

print("Количество ядер:", cores)
print("Рекомендуемое количество потоков:", threads_count)
print(f"Время выполнения: {end - start:.2f} секунд")

#Дополнительное задание

import threading
import time
import random
import os


def work():
    time.sleep(random.uniform(0.5, 2))


cores = os.cpu_count()

for count in [cores, cores * 2]:
    start = time.time()

    threads = []

    for i in range(count):
        t = threading.Thread(target=work)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end = time.time()

    print(f"Потоков: {count}")
    print(f"Время: {end - start:.2f} секунд\n")

    #Вывод:
    #При количестве потоков, равном количеству ядер, программа работает немного
    #медленнее. При количестве потоков в два раза больше обработка происходит
    #быстрее, поэтому такая формула считается оптимальной.