from datetime import date, datetime

# Сегодняшняя дата
today = date.today()
print(today)

# Текущее время
now = datetime.now()
print(now.strftime("%H:%M:%S"))

# Год, месяц и день отдельно
print("Год:", today.year)
print("Месяц:", today.month)
print("День:", today.day)