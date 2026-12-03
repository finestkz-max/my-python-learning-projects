import datetime

# Ввод даты
date_str = input("Введите дату (ГГГГ-ММ-ДД): ")

# Преобразование строки в дату
date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")

# Вывод дня недели
print(date_obj.strftime("%A"))  # На английском