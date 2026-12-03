from multiprocessing import Pool
import random
import math
import time


def calculate(number):
    return (
        number ** 2,
        number ** 3,
        math.sqrt(number)
    )


if __name__ == "__main__":

    numbers = [random.randint(1, 1000) for i in range(500000)]

    start = time.time()

    with Pool() as pool:
        result = pool.map(calculate, numbers)

    pool_time = time.time() - start

    print("Время Pool:", pool_time)

    start = time.time()

    result2 = []

    for number in numbers:
        result2.append((
            number ** 2,
            number ** 3,
            math.sqrt(number)
        ))

    normal_time = time.time() - start

    print("Время for:", normal_time)