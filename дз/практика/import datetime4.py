import datetime

# Текущее время
now = datetime.datetime.now()

# Преобразование в timestamp
ts = now.timestamp()

#  преобразование в datetime
converted_time = datetime.datetime.fromtimestamp(ts)

# Вывод значений
print("Текущее время:", now)
print("Timestamp:", ts)
print("Преобразованное время:", converted_time)

# Сравнение
if now == converted_time:
    print("Значения совпадают")
else:
    print("Значения не совпадают")