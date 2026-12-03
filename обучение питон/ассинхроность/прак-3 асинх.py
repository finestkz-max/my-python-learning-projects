import asyncio
import random


async def get_data(server_name):
    delay = random.randint(1, 5)

    print(f"{server_name} отвечает через {delay} сек.")

    await asyncio.sleep(delay)

    return f"{server_name}: данные получены"


async def main():
    tasks = [
        asyncio.create_task(get_data("Server 1")),
        asyncio.create_task(get_data("Server 2")),
        asyncio.create_task(get_data("Server 3")),
        asyncio.create_task(get_data("Server 4")),
        asyncio.create_task(get_data("Server 5"))
    ]

    done, pending = await asyncio.wait(
        tasks,
        timeout=3
    )

    print("\nСерверы, которые успели ответить:")

    for task in done:
        print(task.result())

    print("\nСерверы, которые не успели ответить:")

    for task in pending:
        print("Сервер ещё не ответил")


asyncio.run(main())