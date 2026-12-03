import asyncio
import random


async def check_server(server_id):
    delay = random.randint(1, 4)

    print(f"Проверяем Server {server_id}")

    try:
        await asyncio.sleep(delay)

        status = random.choice([
            "Доступен",
            "Недоступен"
        ])

        return status

    except asyncio.CancelledError:
        print(f"Server {server_id}: проверка отменена")
        raise


async def main():

    tasks = []

    for i in range(1, 11):
        task = asyncio.create_task(
            check_server(i)
        )

        tasks.append(task)

    available = 0
    unavailable = 0
    timeout = 0

    for i, task in enumerate(tasks, start=1):

        try:
            result = await asyncio.wait_for(
                task,
                timeout=2
            )

            print(f"Server {i}: {result}")

            if result == "Доступен":
                available += 1
            else:
                unavailable += 1

        except asyncio.TimeoutError:
            print(f"Server {i}: Таймаут")

            timeout += 1

            task.cancel()

            try:
                await task
            except asyncio.CancelledError:
                pass

    print("\nСтатистика:")
    print(f"Доступно: {available}")
    print(f"Недоступно: {unavailable}")
    print(f"Таймаут: {timeout}")


asyncio.run(main())