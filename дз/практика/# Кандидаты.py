# Кандидаты
candidates = (
    "Аскаров",
    "Бекмуханов",
    "Ернур",
    "Пешая",
    "Карим",
    "Шаримазданов"
)

# Список голосов
votes = []

print("Кандидаты в выборы:")

for candidate in candidates:
    print("-", candidate)

# Голосование
n = int(input("\nСколько будет голосующих? "))

for i in range(n):

    vote = input("Вы отдаете голос за: ")

    if vote in candidates:
        votes.append(vote)
    else:
        print("Такого кандидата нет!")

# Подсчет голосов
count_votes = {}

for candidate in votes:

    if candidate in count_votes:
        count_votes[candidate] += 1
    else:
        count_votes[candidate] = 1

# Максимальное количество голосов
max_votes = max(count_votes.values())

# Поиск победителей
winners = []

for candidate, count in count_votes.items():

    if count == max_votes:
        winners.append(candidate)

# Если победителей несколько
if len(winners) > 1:

    # сортировка по длине имени
    winners.sort(key=len)

# Победитель
winner = winners[0]

print("\nПобедитель выборов:", winner)
print("Количество голосов:", max_votes)