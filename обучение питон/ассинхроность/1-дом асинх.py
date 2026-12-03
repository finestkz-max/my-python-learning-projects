import asyncio
import random
import time


async def download_file(name):
    delay = random.randint(1, 4)

    print(f"Началась загрузка {name}")

    await asyncio.sleep(delay)

    print(f"Загрузка {name} закончена за {delay} сек.")

    return name, delay


async def main():
    start = time.perf_counter()

    tasks = []

    for i in range(1, 11):
        tasks.append(download_file(f"File {i}"))

    results = await asyncio.gather(*tasks)

    end = time.perf_counter()

    print("\nВсе файлы загружены")
    print(f"Общее время выполнения: {end - start:.2f} секунд")

    fastest = min(results, key=lambda x: x[1])
    slowest = max(results, key=lambda x: x[1])

    print(f"Самый быстрый файл: {fastest[0]} — {fastest[1]} сек.")
    print(f"Самый медленный файл: {slowest[0]} — {slowest[1]} сек.")


asyncio.run(main())