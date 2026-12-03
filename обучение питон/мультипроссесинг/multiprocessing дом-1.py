from multiprocessing import Process, Queue
import time


def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


def worker(start, end, q):
    primes = []

    for number in range(start, end + 1):
        if is_prime(number):
            primes.append(number)

    q.put(primes)


if __name__ == "__main__":

    q = Queue()

    processes = []

    ranges = [
        (1, 25000),
        (25001, 50000),
        (50001, 75000),
        (75001, 100000)
    ]

    start = time.time()

    for r in ranges:
        p = Process(target=worker, args=(r[0], r[1], q))
        processes.append(p)
        p.start()

    all_primes = []

    for p in processes:
        p.join()

    while not q.empty():
        all_primes.extend(q.get())

    parallel_time = time.time() - start

    print("Количество простых чисел:", len(all_primes))
    print("Время (процессы):", parallel_time)

    start = time.time()

    primes = []

    for i in range(1, 100001):
        if is_prime(i):
            primes.append(i)

    normal_time = time.time() - start

    print("Время (обычно):", normal_time)