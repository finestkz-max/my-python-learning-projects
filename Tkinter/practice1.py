import tkinter as tk
from tkinter import messagebox


# Создаём главное окно
root = tk.Tk()
root.title("Анкета пользователя")
root.geometry("400x350")
root.resizable(False, False)


# Переменные StringVar
name_var = tk.StringVar()
surname_var = tk.StringVar()
city_var = tk.StringVar()


# Имя
tk.Label(
    root,
    text="Имя:"
).grid(row=0, column=0, padx=20, pady=15, sticky="e")

name_entry = tk.Entry(
    root,
    textvariable=name_var,
    width=25
)
name_entry.grid(row=0, column=1, padx=10, pady=15)


# Фамилия
tk.Label(
    root,
    text="Фамилия:"
).grid(row=1, column=0, padx=20, pady=10, sticky="e")

surname_entry = tk.Entry(
    root,
    textvariable=surname_var,
    width=25
)
surname_entry.grid(row=1, column=1, padx=10, pady=10)


# Город
tk.Label(
    root,
    text="Город:"
).grid(row=2, column=0, padx=20, pady=10, sticky="e")

city_entry = tk.Entry(
    root,
    textvariable=city_var,
    width=25
)
city_entry.grid(row=2, column=1, padx=10, pady=10)


# Функция показа информации
def show_user():
    name = name_var.get().strip()
    surname = surname_var.get().strip()
    city = city_var.get().strip()

    if not name or not surname:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все обязательные поля"
        )
        return

    result_label.config(
        text=f"Пользователь: {name} {surname}\n"
             f"Город: {city}"
    )


# Функция очистки
def clear():
    name_var.set("")
    surname_var.set("")
    city_var.set("")
    result_label.config(text="")


# Кнопка Показать
show_button = tk.Button(
    root,
    text="Показать",
    width=12,
    command=show_user
)
show_button.grid(row=3, column=0, padx=10, pady=20)


# Кнопка Очистить
clear_button = tk.Button(
    root,
    text="Очистить",
    width=12,
    command=clear
)
clear_button.grid(row=3, column=1, padx=10, pady=20)


# Область результата
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    justify="left"
)
result_label.grid(
    row=4,
    column=0,
    columnspan=2,
    pady=20
)


root.mainloop()