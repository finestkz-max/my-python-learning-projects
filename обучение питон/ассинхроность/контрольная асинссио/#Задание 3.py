#Задание 3. Асинхронная обработка заказов

import asyncio
import time


async def process_order(order_id):
    print(f"Заказ №{order_id} получен")

    await asyncio.sleep(1)

    print(f"Заказ №{order_id} оплачен")

    await asyncio.sleep(1)

    print(f"Заказ №{order_id} отправлен")

    await asyncio.sleep(1)


async def main():
    start = time.time()

    tasks = []

    for i in range(1, 6):
        task = asyncio.create_task(
            process_order(i)
        )

        tasks.append(task)

    await asyncio.gather(*tasks)

    end = time.time()

    print(
        f"\nАсинхронное выполнение: "
        f"{end - start:.2f} сек."
    )


asyncio.run(main())

#Последовательный вариант

import asyncio
import time


async def process_order(order_id):
    print(f"Заказ №{order_id} получен")

    await asyncio.sleep(1)

    print(f"Заказ №{order_id} оплачен")

    await asyncio.sleep(1)

    print(f"Заказ №{order_id} отправлен")

    await asyncio.sleep(1)


async def main():
    start = time.time()

    for i in range(1, 6):
        await process_order(i)

    end = time.time()

    print(
        f"Последовательное выполнение: "
        f"{end - start:.2f} сек."
    )


asyncio.run(main())