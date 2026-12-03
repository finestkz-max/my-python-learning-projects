import tkinter as tk

# Создаём главное окно
window = tk.Tk()

# Заголовок
window.title("Моё приложение")

# Размер и начальная позиция:
# ширина 500, высота 300,
# 300 пикселей вправо, 150 вниз
window.geometry("500x300+300+150")

# Запрещаем пользователю изменять размер
window.resizable(False, False)

# Минимальный размер
window.minsize(500, 300)

# Максимальный размер
window.maxsize(500, 300)

# Выводим текущую геометрию в консоль
print(window.geometry())

# Запускаем окно
window.mainloop()