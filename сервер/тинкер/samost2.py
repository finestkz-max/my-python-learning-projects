import tkinter as tk
from tkinter import ttk

# Создаём окно
window = tk.Tk()

# Заголовок
window.title("Авторизация")

# Размер окна
window.geometry("350x250")

# Label Логин
login_label = ttk.Label(window, text="Логин")
login_label.pack(pady=(30, 5))

# Поле для логина
login_entry = ttk.Entry(window)
login_entry.pack()

# Label Пароль
password_label = ttk.Label(window, text="Пароль")
password_label.pack(pady=(15, 5))

# Поле для пароля
password_entry = ttk.Entry(window, show="*")
password_entry.pack()

# Кнопка
login_button = ttk.Button(window, text="Войти")
login_button.pack(pady=20)

# Меняем текст кнопки через config()
login_button.config(text="Войти")

# Получаем значение text и выводим в консоль
print("Текст кнопки:", login_button.cget("text"))

# Запускаем приложение
window.mainloop()