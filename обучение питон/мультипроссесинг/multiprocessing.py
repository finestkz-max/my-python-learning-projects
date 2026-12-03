from multiprocessing import Process, Pool, Queue
import random
import time


def worker(number):
    print(f"Я процесс №{number}")


def square(number):
    return number ** 2


def cube(number, q):
    q.put(number ** 3)


def part_sum(data):
    return sum(data)


if __name__ == "__main__":

    # Задание 1

    print("===== Задание 1 =====")

    processes = []

    for i in range(1, 6):
        p = Process(target=worker, args=(i,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    # Задание 2

    print("\n===== Задание 2 =====")

    with Pool(4) as pool:
        result = pool.map(square, range(1, 101))

    print(result)

    # Задание 3

    print("\n===== Задание 3 =====")

    q = Queue()
    processes = []

    for i in range(1, 11):
        p = Process(target=cube, args=(i, q))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    while not q.empty():
        print(q.get())

    # Задание 4

    print("\n===== Задание 4 =====")

    numbers = [random.randint(1, 100) for i in range(1000000)]

    part = len(numbers) // 4

    parts = [
        numbers[:part],
        numbers[part:part * 2],
        numbers[part * 2:part * 3],
        numbers[part * 3:]
    ]

    start = time.time()

    with Pool(4) as pool:
        sums = pool.map(part_sum, parts)

    parallel_sum = sum(sums)
    parallel_time = time.time() - start

    start = time.time()

    normal_sum = sum(numbers)
    normal_time = time.time() - start

    print("Сумма (процессы):", parallel_sum)
    print("Время:", parallel_time)

    print("Сумма (обычно):", normal_sum)
    print("Время:", normal_time)