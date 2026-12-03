import datetime

# Текущая дата и время
now = datetime.datetime.now()

# 1. Формат YYYYMMDD
print(now.strftime("%Y%m%d"))

# 2. Формат DD/MM/YYYY
print(now.strftime("%d/%m/%Y"))

# 3. Формат Day-Month-Year Hour:Minute:Second
print(now.strftime("%d-%m-%Y %H:%M:%S"))