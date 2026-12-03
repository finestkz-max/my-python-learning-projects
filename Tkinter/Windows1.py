import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Центр уведомлений")
root.geometry("550x500")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"
ORANGE = "#E69500"
RED = "#D9534F"

root.configure(bg=BG)


def show_information():
    messagebox.showinfo(
        "Информация",
        "Это информационное сообщение!"
    )


def show_warning():
    messagebox.showwarning(
        "Предупреждение",
        "Внимание! Проверьте введённые данные."
    )


def show_error():
    messagebox.showerror(
        "Ошибка",
        "Произошла ошибка. Попробуйте ещё раз."
    )


def delete_account():
    answer = messagebox.askyesno(
        "Удаление аккаунта",
        "Вы действительно хотите удалить аккаунт?"
    )

    if answer:
        messagebox.showinfo(
            "Результат",
            "Аккаунт успешно удалён."
        )

        status_label.config(
            text="Статус: аккаунт удалён",
            fg=RED
        )
    else:
        messagebox.showinfo(
            "Результат",
            "Операция отменена."
        )

        status_label.config(
            text="Статус: удаление отменено",
            fg=GREEN
        )


def delete_account_with_cancel():
    answer = messagebox.askyesnocancel(
        "Удаление аккаунта",
        "Вы действительно хотите удалить аккаунт?"
    )

    if answer is True:
        messagebox.showinfo(
            "Результат",
            "Аккаунт успешно удалён."
        )

        status_label.config(
            text="Статус: аккаунт удалён",
            fg=RED
        )

    elif answer is False:
        messagebox.showinfo(
            "Результат",
            "Операция отменена."
        )

        status_label.config(
            text="Статус: удаление отменено",
            fg=GREEN
        )

    else:
        status_label.config(
            text="Статус: действие отменено",
            fg=ORANGE
        )


title = tk.Label(
    root,
    text="Центр уведомлений",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=30)

description = tk.Label(
    root,
    text="Выберите действие:",
    font=("Arial", 13),
    bg=BG,
    fg=TEXT
)
description.pack(pady=10)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=10)

info_button = tk.Button(
    buttons_frame,
    text="Показать информацию",
    command=show_information,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=20,
    pady=10,
    width=23,
    relief="flat",
    cursor="hand2"
)
info_button.pack(pady=7)

warning_button = tk.Button(
    buttons_frame,
    text="Показать предупреждение",
    command=show_warning,
    font=("Arial", 11, "bold"),
    bg=ORANGE,
    fg=WHITE,
    padx=20,
    pady=10,
    width=23,
    relief="flat",
    cursor="hand2"
)
warning_button.pack(pady=7)

error_button = tk.Button(
    buttons_frame,
    text="Показать ошибку",
    command=show_error,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    padx=20,
    pady=10,
    width=23,
    relief="flat",
    cursor="hand2"
)
error_button.pack(pady=7)

delete_button = tk.Button(
    root,
    text="Удалить аккаунт",
    command=delete_account,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    padx=25,
    pady=10,
    relief="flat",
    cursor="hand2"
)
delete_button.pack(pady=(15, 5))

cancel_button = tk.Button(
    root,
    text="Удалить аккаунт (с отменой)",
    command=delete_account_with_cancel,
    font=("Arial", 10),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
cancel_button.pack(pady=5)

status_label = tk.Label(
    root,
    text="Статус: ожидание действия",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=TEXT
)
status_label.pack(pady=10)

root.mainloop()