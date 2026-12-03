import asyncio
import random
import time


async def fetch_data(source_id):
    delay = random.randint(1, 3)

    print(f"Источник {source_id} начал загрузку")

    await asyncio.sleep(delay)

    return f"Источник {source_id}: данные загружены за {delay} сек."


async def main():
    start = time.perf_counter()

    tasks = []

    for i in range(1, 6):
        task = asyncio.create_task(fetch_data(i))
        tasks.append(task)

    print("Все задачи запущены")

    results = await asyncio.gather(*tasks)

    print("\nРезультаты:")

    for result in results:
        print(result)

    end = time.perf_counter()

    print(f"\nОбщее время выполнения: {end - start:.2f} секунд")


asyncio.run(main())