import asyncio
import random


async def request_api(request_id, semaphore):

    async with semaphore:

        print(f"Запрос {request_id} начал выполнение")

        delay = random.randint(1, 3)

        await asyncio.sleep(delay)

        print(f"Запрос {request_id} завершён")


async def main():

    semaphore = asyncio.Semaphore(5)

    tasks = []

    for i in range(1, 21):
        task = asyncio.create_task(
            request_api(i, semaphore)
        )

        tasks.append(task)

    await asyncio.gather(*tasks)

    print("\nВсе запросы завершены")


asyncio.run(main())