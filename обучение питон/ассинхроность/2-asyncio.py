import asyncio
import random


async def process_order(order_id):
    delay = random.randint(1, 5)

    print(f"Заказ №{order_id} начал обработку")

    try:
        await asyncio.sleep(delay)

        print(f"Заказ №{order_id} обработан за {delay} сек.")
        return f"Заказ №{order_id} обработан"

    except asyncio.CancelledError:
        print(f"Заказ №{order_id} отменён")
        raise


async def main():
    tasks = []

    for i in range(1, 6):
        task = asyncio.create_task(process_order(i))
        tasks.append(task)

    for i, task in enumerate(tasks, start=1):

        try:
            result = await asyncio.wait_for(task, timeout=3)
            print(result)

        except asyncio.TimeoutError:
            print(f"Заказ №{i} отменён по таймауту")
            task.cancel()

            try:
                await task
            except asyncio.CancelledError:
                pass


asyncio.run(main())