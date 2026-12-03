import tkinter as tk
from tkinter import messagebox


# Главное окно
root = tk.Tk()
root.title("Настройки пользователя")
root.geometry("400x350")
root.resizable(False, False)


# Переменная пола
gender_var = tk.StringVar(value="Мужской")


# Переменные Checkbutton
notifications_var = tk.BooleanVar(value=False)
save_password_var = tk.BooleanVar(value=False)
dark_theme_var = tk.BooleanVar(value=False)


# Заголовок
tk.Label(
    root,
    text="Настройки пользователя",
    font=("Arial", 16, "bold")
).pack(pady=15)


# Пол
tk.Label(
    root,
    text="Выбор пола:",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=30)


tk.Radiobutton(
    root,
    text="Мужской",
    variable=gender_var,
    value="Мужской"
).pack(anchor="w", padx=50)


tk.Radiobutton(
    root,
    text="Женский",
    variable=gender_var,
    value="Женский"
).pack(anchor="w", padx=50)


# Дополнительные настройки
tk.Label(
    root,
    text="Дополнительные настройки:",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=30, pady=(15, 5))


tk.Checkbutton(
    root,
    text="Получать уведомления",
    variable=notifications_var
).pack(anchor="w", padx=50)


tk.Checkbutton(
    root,
    text="Сохранить пароль",
    variable=save_password_var
).pack(anchor="w", padx=50)


tk.Checkbutton(
    root,
    text="Использовать тёмную тему",
    variable=dark_theme_var
).pack(anchor="w", padx=50)


# Применить настройки
def apply_settings():
    gender = gender_var.get()

    notifications = (
        "включены"
        if notifications_var.get()
        else "выключены"
    )

    save_password = (
        "включено"
        if save_password_var.get()
        else "выключено"
    )

    dark_theme = (
        "включена"
        if dark_theme_var.get()
        else "выключена"
    )

    result = (
        f"Пол: {gender}\n"
        f"Уведомления: {notifications}\n"
        f"Сохранение пароля: {save_password}\n"
        f"Тёмная тема: {dark_theme}"
    )

    messagebox.showinfo(
        "Выбранные настройки",
        result
    )


# Сброс настроек
def reset_settings():
    gender_var.set("Мужской")
    notifications_var.set(False)
    save_password_var.set(False)
    dark_theme_var.set(False)


# Кнопки
buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=20)


tk.Button(
    buttons_frame,
    text="Применить",
    width=12,
    command=apply_settings
).pack(side="left", padx=5)


tk.Button(
    buttons_frame,
    text="Сбросить",
    width=12,
    command=reset_settings
).pack(side="left", padx=5)


root.mainloop()