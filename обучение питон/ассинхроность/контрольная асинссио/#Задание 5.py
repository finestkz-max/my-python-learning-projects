#Задание 5. Сравнение подходов

import time
import threading
import asyncio



# 1. Последовательный вариант


def task(number):
    time.sleep(1)
    print(f"Задача {number} выполнена")


start = time.time()

for i in range(1, 11):
    task(i)

end = time.time()

sequential_time = end - start

print(
    f"\nПоследовательное выполнение: "
    f"{sequential_time:.2f} сек."
)

# 2. Многопоточность


start = time.time()

threads = []

for i in range(1, 11):
    thread = threading.Thread(
        target=task,
        args=(i,)
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


end = time.time()

thread_time = end - start

print(
    f"\nМногопоточность: "
    f"{thread_time:.2f} сек."
)

-
# 3. Asyncio


async def async_task(number):
    await asyncio.sleep(1)
    print(f"Асинхронная задача {number} выполнена")


async def async_main():
    start = time.time()

    tasks = []

    for i in range(1, 11):
        task = asyncio.create_task(
            async_task(i)
        )

        tasks.append(task)

    await asyncio.gather(*tasks)

    end = time.time()

    return end - start


asyncio_time = asyncio.run(async_main())

print(
    f"\nAsyncio: "
    f"{asyncio_time:.2f} сек."
)
