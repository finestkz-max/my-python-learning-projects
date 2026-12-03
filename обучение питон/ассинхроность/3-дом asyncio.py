import asyncio
import random
import time


async def check_order(order_id):
    print(f"Заказ {order_id}: проверка")

    await asyncio.sleep(random.randint(1, 2))

    return True


async def pay_order(order_id):
    print(f"Заказ {order_id}: оплата")

    await asyncio.sleep(random.randint(1, 2))

    # Иногда оплата не проходит
    if random.random() < 0.2:
        return False

    return True


async def send_order(order_id):
    print(f"Заказ {order_id}: отправка")

    await asyncio.sleep(random.randint(1, 2))

    return True


async def process_order(order_id, semaphore):

    async with semaphore:

        try:
            # Первый этап
            check_result = await check_order(order_id)

            if not check_result:
                print(f"Заказ {order_id}: ошибка проверки")
                return False

            # Второй этап
            payment_result = await pay_order(order_id)

            if not payment_result:
                print(f"Заказ {order_id}: ошибка оплаты")
                return False

            # Третий этап
            await send_order(order_id)

            print(f"Заказ {order_id} успешно обработан")

            return True

        except Exception as error:
            print(f"Заказ {order_id}: произошла ошибка")
            return False


async def main():

    start = time.perf_counter()

    orders = list(range(1, 31))

    semaphore = asyncio.Semaphore(5)

    tasks = []

    for order_id in orders:

        task = asyncio.create_task(
            process_order(order_id, semaphore)
        )

        tasks.append(task)

    results = await asyncio.gather(*tasks)

    successful = results.count(True)
    errors = results.count(False)

    end = time.perf_counter()

    print("\nИтог:")
    print(f"Успешно обработано заказов: {successful}")
    print(f"Заказов с ошибкой: {errors}")
    print(f"Общее время выполнения: {end - start:.2f} секунд")


asyncio.run(main())