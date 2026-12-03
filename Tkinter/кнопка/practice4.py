import tkinter as tk
from tkinter import messagebox


# Функция регистрации
def register():
    name = name_entry.get().strip()
    surname = surname_entry.get().strip()
    login = login_entry.get().strip()
    password = password_entry.get().strip()

    # Проверяем заполнение всех полей
    if name and surname and login and password:
        messagebox.showinfo(
            "Регистрация",
            "Регистрация выполнена"
        )
    else:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все поля"
        )


# Функция очистки
def clear_form(event=None):
    name_entry.delete(0, tk.END)
    surname_entry.delete(0, tk.END)
    login_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


# Создаём окно
root = tk.Tk()
root.title("Регистрация пользователя")
root.geometry("400x300")
root.resizable(False, False)


# Имя
tk.Label(
    root,
    text="Имя:"
).grid(row=0, column=0, padx=20, pady=15, sticky="e")

name_entry = tk.Entry(root, width=25)
name_entry.grid(row=0, column=1, padx=10, pady=15)


# Фамилия
tk.Label(
    root,
    text="Фамилия:"
).grid(row=1, column=0, padx=20, pady=5, sticky="e")

surname_entry = tk.Entry(root, width=25)
surname_entry.grid(row=1, column=1, padx=10, pady=5)


# Логин
tk.Label(
    root,
    text="Логин:"
).grid(row=2, column=0, padx=20, pady=5, sticky="e")

login_entry = tk.Entry(root, width=25)
login_entry.grid(row=2, column=1, padx=10, pady=5)


# Пароль
tk.Label(
    root,
    text="Пароль:"
).grid(row=3, column=0, padx=20, pady=5, sticky="e")

password_entry = tk.Entry(
    root,
    width=25,
    show="*"
)
password_entry.grid(row=3, column=1, padx=10, pady=5)


# Кнопка регистрации
register_button = tk.Button(
    root,
    text="Зарегистрироваться",
    command=register
)
register_button.grid(
    row=4,
    column=0,
    columnspan=2,
    pady=20
)


# Enter = регистрация
root.bind("<Return>", lambda event: register())

# Escape = очистка
root.bind("<Escape>", clear_form)


root.mainloop()