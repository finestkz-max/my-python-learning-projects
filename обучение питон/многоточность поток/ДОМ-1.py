import threading
import random

votes = {
    "Кандидат A": 0,
    "Кандидат B": 0,
    "Кандидат C": 0
}

lock = threading.Lock()


def voting_station():
    for i in range(100):
        candidate = random.choice(list(votes.keys()))

        with lock:
            votes[candidate] += 1


threads = []

for i in range(15):
    t = threading.Thread(target=voting_station)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Результаты выборов:")

total = 0

for candidate, count in votes.items():
    print(candidate, "-", count)
    total += count

print("Всего голосов:", total)