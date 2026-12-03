import datetime

# Даны два времени
start = datetime.datetime(2026, 1, 1, 10, 0, 0)
end = datetime.datetime(2026, 1, 2, 15, 30, 0)

# Разница
difference = end - start

# Получаем дни
days = difference.days

# Получаем секунды
seconds = difference.seconds

# Переводим в часы и минуты
hours = seconds // 3600
minutes = (seconds % 3600) // 60

# Вывод
print(days, "день", hours, "часов", minutes, "минут")