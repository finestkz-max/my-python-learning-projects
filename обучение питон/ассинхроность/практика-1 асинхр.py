import asyncio
import time


async def download_file(name, delay):
    print(f"Начинаем загрузку {name}")
    await asyncio.sleep(delay)
    print(f"{name} загружен")


async def process_file(name):
    print(f"Обрабатываем {name}")
    await asyncio.sleep(1)
    print(f"{name} обработан")


async def main():
    # Последовательная загрузка
    print("Последовательная загрузка:")

    start = time.perf_counter()

    await download_file("file1.txt", 2)
    await download_file("file2.txt", 3)
    await download_file("file3.txt", 1)

    end = time.perf_counter()

    print(f"Время последовательной загрузки: {end - start:.2f} секунд")

    # Асинхронная загрузка
    print("\nАсинхронная загрузка:")

    start = time.perf_counter()

    await asyncio.gather(
        download_file("file1.txt", 2),
        download_file("file2.txt", 3),
        download_file("file3.txt", 1)
    )

    end = time.perf_counter()

    print(f"Время асинхронной загрузки: {end - start:.2f} секунд")


asyncio.run(main())