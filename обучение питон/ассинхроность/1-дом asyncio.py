import asyncio
import random
import time


async def download_file(file_name):
    print(f"Начало скачивания {file_name}")

    delay = random.randint(1, 5)

    await asyncio.sleep(delay)

    print(f"{file_name} скачан")

    return f"{file_name} скачан за {delay} секунд"


async def main():
    start = time.perf_counter()

    tasks = []

    for i in range(1, 11):
        task = asyncio.create_task(
            download_file(f"file_{i}")
        )
        tasks.append(task)

    results = await asyncio.gather(*tasks)

    end = time.perf_counter()

    print("\nРезультаты загрузки:")

    for result in results:
        print(result)

    print(f"\nОбщее время выполнения: {end - start:.2f} секунд")

    return results


asyncio.run(main())