#Задание 4. Мультипроцессорное вычисление

import multiprocessing
import time


numbers = list(range(1, 11))


def calculate(number):
    result = 0

    for i in range(1_000_000):
        result += (i * number) ** 2

    return result


def worker(number, queue):
    result = calculate(number)
    queue.put((number, result))


if __name__ == "__main__":

    # Последовательное выполнение
    start = time.time()

    results = []

    for number in numbers:
        result = calculate(number)
        results.append(result)

    end = time.time()

    print(
        f"Последовательное выполнение: "
        f"{end - start:.2f} сек."
    )


    # Многопроцессорное выполнение
    start = time.time()

    queue = multiprocessing.Queue()

    processes = []

    for number in numbers:
        process = multiprocessing.Process(
            target=worker,
            args=(number, queue)
        )

        processes.append(process)
        process.start()


    for process in processes:
        process.join()


    results = []

    for i in numbers:
        number, result = queue.get()
        results.append((number, result))


    end = time.time()

    print(
        f"Многопроцессорное выполнение: "
        f"{end - start:.2f} сек."
    )

    print("\nРезультаты:")

    for number, result in results:
        print(f"{number}: {result}")
# Вывод
#При последовательном выполнении программа работала 1.00 секунды,а при использовании нескольких процессов - 0.51 секунды.Многопроцессорный вариант оказался быстрее,
#так как вычисления выполнялись одновременно в нескольких процессах. Порядок получения результатов отличается, потому что процессы завершают работу в разное время.