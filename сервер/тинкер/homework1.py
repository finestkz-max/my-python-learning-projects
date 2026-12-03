import tkinter as tk


# Функция закрытия приложения
def close_app():
    print("Приложение закрывается")
    root.destroy()


# Создаём главное окно
root = tk.Tk()

# Заголовок
root.title("О программе")

# Размер окна
root.geometry("400x250")

# Запрещаем изменение размера
root.resizable(False, False)


# Информация о программе
title_label = tk.Label(
    root,
    text="Моё приложение",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=(35, 10))

version_label = tk.Label(
    root,
    text="Версия: 1.0"
)
version_label.pack(pady=5)

author_label = tk.Label(
    root,
    text="Автор: Aizhan"
)
author_label.pack(pady=5)


# Кнопка закрытия
close_button = tk.Button(
    root,
    text="Закрыть",
    command=close_app
)
close_button.pack(pady=20)


# Обрабатываем закрытие окна через крестик
root.protocol("WM_DELETE_WINDOW", close_app)


# Запускаем приложение
root.mainloop()