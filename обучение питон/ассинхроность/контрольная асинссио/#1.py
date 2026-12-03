#1. Многопоточная загрузка файлов
import time
import random
import threading


def download_file(filename):
    print(f"Начинается загрузка: {filename}")

    time.sleep(random.randint(1, 3))

    print(f"Загрузка завершена: {filename}")


files = [
    "file1.txt",
    "file2.txt",
    "file3.txt",
    "file4.txt",
    "file5.txt"
]


# Последовательная загрузка
start = time.time()

for file in files:
    download_file(file)

end = time.time()

print(f"\nПоследовательное выполнение: {end - start:.2f} сек.")


# Многопоточная загрузка
start = time.time()

threads = []

for file in files:
    thread = threading.Thread(
        target=download_file,
        args=(file,)
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()

end = time.time()

print(f"\nМногопоточное выполнение: {end - start:.2f} сек.")

#Вывод
#При последовательном выполнении каждый файл загружается один за другим. Поэтому общее время получается примерно равным сумме времени всех загрузок.
#При использовании потоков файлы могут загружаться одновременно, поэтому программа выполняется быстрее.