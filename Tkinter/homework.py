import tkinter as tk
from tkinter import messagebox


# Главное окно
root = tk.Tk()
root.title("Регистрация пользователя")
root.geometry("500x500")
root.resizable(False, False)


# Переменные Tkinter
name_var = tk.StringVar()
surname_var = tk.StringVar()
login_var = tk.StringVar()
password_var = tk.StringVar()
repeat_password_var = tk.StringVar()

gender_var = tk.StringVar(value="Мужской")
agree_var = tk.BooleanVar(value=False)
show_password_var = tk.BooleanVar(value=False)


# Заголовок
tk.Label(
    root,
    text="Регистрация пользователя",
    font=("Arial", 18, "bold")
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=20
)


# Имя
tk.Label(root, text="Имя:").grid(
    row=1, column=0, padx=20, pady=8, sticky="e"
)

name_entry = tk.Entry(
    root,
    textvariable=name_var,
    width=30
)
name_entry.grid(
    row=1, column=1, padx=20, pady=8
)


# Фамилия
tk.Label(root, text="Фамилия:").grid(
    row=2, column=0, padx=20, pady=8, sticky="e"
)

surname_entry = tk.Entry(
    root,
    textvariable=surname_var,
    width=30
)
surname_entry.grid(
    row=2, column=1, padx=20, pady=8
)


# Логин
tk.Label(root, text="Логин:").grid(
    row=3, column=0, padx=20, pady=8, sticky="e"
)

login_entry = tk.Entry(
    root,
    textvariable=login_var,
    width=30
)
login_entry.grid(
    row=3, column=1, padx=20, pady=8
)


# Пароль
tk.Label(root, text="Пароль:").grid(
    row=4, column=0, padx=20, pady=8, sticky="e"
)

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    width=30,
    show="*"
)
password_entry.grid(
    row=4, column=1, padx=20, pady=8
)


# Повтор пароля
tk.Label(root, text="Повтор пароля:").grid(
    row=5, column=0, padx=20, pady=8, sticky="e"
)

repeat_password_entry = tk.Entry(
    root,
    textvariable=repeat_password_var,
    width=30,
    show="*"
)
repeat_password_entry.grid(
    row=5, column=1, padx=20, pady=8
)


# Пол
tk.Label(
    root,
    text="Пол:",
    font=("Arial", 11, "bold")
).grid(
    row=6,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

gender_frame = tk.Frame(root)
gender_frame.grid(
    row=6,
    column=1,
    sticky="w"
)

tk.Radiobutton(
    gender_frame,
    text="Мужской",
    variable=gender_var,
    value="Мужской"
).pack(side="left")

tk.Radiobutton(
    gender_frame,
    text="Женский",
    variable=gender_var,
    value="Женский"
).pack(side="left")


# Согласие с правилами
agree_check = tk.Checkbutton(
    root,
    text="Я согласен с правилами",
    variable=agree_var
)
agree_check.grid(
    row=7,
    column=0,
    columnspan=2,
    pady=10
)


# Показать пароль
def toggle_password():
    if show_password_var.get():
        password_entry.config(show="")
        repeat_password_entry.config(show="")
    else:
        password_entry.config(show="*")
        repeat_password_entry.config(show="*")


show_password_check = tk.Checkbutton(
    root,
    text="Показать пароль",
    variable=show_password_var,
    command=toggle_password
)
show_password_check.grid(
    row=8,
    column=0,
    columnspan=2
)


# Регистрация
def register():
    name = name_var.get().strip()
    surname = surname_var.get().strip()
    login = login_var.get().strip()
    password = password_var.get()
    repeat_password = repeat_password_var.get()

    # Проверка обязательных полей
    if not name or not surname or not login or not password or not repeat_password:
        messagebox.showerror(
            "Ошибка",
            "Заполните все обязательные поля."
        )
        return

    # Проверка длины пароля
    if len(password) < 6:
        messagebox.showerror(
            "Ошибка",
            "Пароль должен содержать не менее 6 символов."
        )
        return

    # Проверка совпадения паролей
    if password != repeat_password:
        messagebox.showerror(
            "Ошибка",
            "Пароль и повтор пароля не совпадают."
        )
        return

    # Проверка согласия
    if not agree_var.get():
        messagebox.showerror(
            "Ошибка",
            "Необходимо согласиться с правилами."
        )
        return

    # Успешная регистрация
    messagebox.showinfo(
        "Регистрация",
        "Регистрация успешно выполнена!"
    )


# Кнопка
tk.Button(
    root,
    text="Зарегистрироваться",
    width=20,
    command=register
).grid(
    row=9,
    column=0,
    columnspan=2,
    pady=20
)


root.mainloop()