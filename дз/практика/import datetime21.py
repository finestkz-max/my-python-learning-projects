import datetime

# Ввод даты события
date_str = input("Введите дату события (ГГГГ-ММ-ДД): ")

# Преобразование строки в дату
event_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()

# Сегодняшняя дата
today = datetime.date.today()

# Разница между датами
difference = event_date - today

# Проверка даты
if difference.days > 0:
    print("До события осталось:", difference.days, "дней")
elif difference.days == 0:
    print("Событие сегодня!")
else:
    print("Событие уже прошло")