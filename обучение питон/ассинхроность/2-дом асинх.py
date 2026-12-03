import asyncio
import random


async def check_server(name):
    delay = random.randint(1, 3)

    await asyncio.sleep(delay)

    available = random.choice([True, False])

    if available:
        print(f"{name}: доступен")
        return True
    else:
        print(f"{name}: недоступен")
        return False


async def main():
    servers = [
        "Server 1",
        "Server 2",
        "Server 3",
        "Server 4",
        "Server 5"
    ]

    results = await asyncio.gather(
        check_server(servers[0]),
        check_server(servers[1]),
        check_server(servers[2]),
        check_server(servers[3]),
        check_server(servers[4])
    )

    available = results.count(True)
    unavailable = results.count(False)

    print("\nСтатистика:")
    print(f"Доступно: {available}")
    print(f"Недоступно: {unavailable}")


asyncio.run(main())