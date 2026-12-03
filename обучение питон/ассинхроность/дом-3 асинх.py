import asyncio
import random


async def get_user(user_id):
    delay = random.randint(1, 5)

    await asyncio.sleep(delay)

    # Иногда будет ошибка
    if random.random() < 0.1:
        raise Exception("Ошибка API")

    return {
        "id": user_id,
        "name": f"User {user_id}",
        "age": random.randint(18, 60)
    }


async def get_user_with_timeout(user_id):
    try:
        result = await asyncio.wait_for(
            get_user(user_id),
            timeout=3
        )

        return "success", result

    except asyncio.TimeoutError:
        return "timeout", user_id

    except Exception as error:
        return "error", user_id


async def main():
    tasks = []

    # Создаём 20 задач
    for user_id in range(1, 21):
        task = asyncio.create_task(
            get_user_with_timeout(user_id)
        )

        tasks.append(task)

    print("Все запросы запущены")

    # Ждём выполнения всех задач
    results = await asyncio.gather(*tasks)

    users = []
    errors = 0
    timeouts = 0

    for status, result in results:

        if status == "success":
            users.append(result)

        elif status == "error":
            errors += 1

        elif status == "timeout":
            timeouts += 1

    print("\nРезультат:")
    print(f"Получено пользователей: {len(users)}")
    print(f"Ошибок: {errors}")
    print(f"Таймаутов: {timeouts}")

    print("\nПолученные пользователи:")

    for user in users:
        print(user)


asyncio.run(main())