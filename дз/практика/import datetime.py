import datetime

# Даны две даты
date1 = datetime.datetime(2025, 1, 1)
date2 = datetime.datetime.now()

# Разница между датами
difference = date2 - date1

# Количество дней
days = difference.days

# Количество часов
hours = difference.total_seconds() // 3600

# Количество минут
minutes = difference.total_seconds() // 60

# Вывод
print("Разница:", difference)
print("Дней:", days)
print("Часов:", int(hours))
print("Минут:", int(minutes))