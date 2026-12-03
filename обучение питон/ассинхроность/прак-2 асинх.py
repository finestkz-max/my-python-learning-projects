import asyncio


async def check_stock():
    await asyncio.sleep(2)
    return "Товар есть на складе"


async def calculate_delivery():
    await asyncio.sleep(3)
    return "Доставка: 2000 тенге"


async def calculate_price():
    await asyncio.sleep(1)
    return "Цена товара: 15000 тенге"


async def main():
    task1 = asyncio.create_task(check_stock())
    task2 = asyncio.create_task(calculate_delivery())
    task3 = asyncio.create_task(calculate_price())

    print("Все задачи запущены")

    result1 = await task1
    result2 = await task2
    result3 = await task3

    print(result1)
    print(result2)
    print(result3)


asyncio.run(main())