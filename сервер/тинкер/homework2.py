import tkinter as tk


# Функция применения настроек
def apply_settings():
    # Полноэкранный режим
    if fullscreen_var.get():
        root.attributes("-fullscreen", True)
    else:
        root.attributes("-fullscreen", False)

    # Прозрачность
    if transparent_var.get():
        root.attributes("-alpha", 0.7)
    else:
        root.attributes("-alpha", 1.0)

    # Изменяем заголовок в зависимости от имени
    name = name_entry.get().strip()

    if name:
        root.title(f"Настройки — {name}")
    else:
        root.title("Настройки")


# Функция закрытия
def close_app():
    root.destroy()


# Создаём окно
root = tk.Tk()

# Заголовок
root.title("Настройки")

# Размер
root.geometry("400x300")

# Запрещаем изменение размера
root.resizable(False, False)


# Имя пользователя
name_label = tk.Label(
    root,
    text="Имя пользователя:"
)
name_label.pack(pady=(25, 5))

name_entry = tk.Entry(root, width=30)
name_entry.pack()


# Переменная полноэкранного режима
fullscreen_var = tk.BooleanVar(value=False)

fullscreen_check = tk.Checkbutton(
    root,
    text="Полноэкранный режим",
    variable=fullscreen_var
)
fullscreen_check.pack(pady=10)


# Переменная прозрачности
transparent_var = tk.BooleanVar(value=False)

transparent_check = tk.Checkbutton(
    root,
    text="Прозрачное окно",
    variable=transparent_var
)
transparent_check.pack(pady=5)


# Кнопка применить
apply_button = tk.Button(
    root,
    text="Применить",
    command=apply_settings
)
apply_button.pack(pady=15)


# Кнопка закрыть
close_button = tk.Button(
    root,
    text="Закрыть",
    command=close_app
)
close_button.pack()


root.mainloop()