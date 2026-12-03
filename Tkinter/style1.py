import tkinter as tk
from tkinter import messagebox
from tkinter import font

root = tk.Tk()
root.title("Регистрация")
root.geometry("600x500")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
DARK_PURPLE = "#493078"
LIGHT_PURPLE = "#E9DFFF"
WHITE = "#FFFFFF"
TEXT = "#3F3A4A"
GREEN = "#4CAF50"
RED = "#D9534F"

root.configure(bg=BG)

title_font = font.Font(
    root,
    family="Arial",
    size=24,
    weight="bold"
)

label_font = font.Font(
    root,
    family="Arial",
    size=12,
    weight="bold"
)

entry_font = font.Font(
    root,
    family="Verdana",
    size=11
)


def register():
    name = name_entry.get().strip()
    surname = surname_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not surname or not email:
        messagebox.showwarning(
            "Внимание",
            "Пожалуйста, заполните все поля."
        )
        status_label.config(
            text="Заполните все поля",
            fg=RED
        )
        return

    messagebox.showinfo(
        "Регистрация",
        f"Регистрация успешна!\n\n"
        f"Имя: {name}\n"
        f"Фамилия: {surname}\n"
        f"Email: {email}"
    )

    status_label.config(
        text="Регистрация выполнена успешно!",
        fg=GREEN
    )


def clear_form():
    name_entry.delete(0, tk.END)
    surname_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

    status_label.config(
        text="Форма очищена",
        fg=PURPLE
    )


def button_enter(event):
    event.widget.config(
        bg=DARK_PURPLE,
        cursor="hand2"
    )


def button_leave(event):
    event.widget.config(
        bg=PURPLE,
        cursor="arrow"
    )


title = tk.Label(
    root,
    text="Регистрация",
    font=title_font,
    bg=BG,
    fg=DARK_PURPLE,
    cursor="question_arrow"
)
title.pack(pady=25)


description = tk.Label(
    root,
    text="Заполните данные для регистрации",
    font=("Arial", 11, "italic"),
    bg=BG,
    fg=TEXT,
    cursor="question_arrow"
)
description.pack(pady=(0, 15))


form_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=30,
    pady=20,
    highlightbackground=LIGHT_PURPLE,
    highlightthickness=2
)
form_frame.pack(
    padx=35,
    fill="x"
)


name_label = tk.Label(
    form_frame,
    text="Имя:",
    font=label_font,
    bg=WHITE,
    fg=TEXT,
    cursor="arrow"
)
name_label.grid(
    row=0,
    column=0,
    sticky="w",
    pady=12
)


name_entry = tk.Entry(
    form_frame,
    font=entry_font,
    width=30,
    relief="solid",
    bd=1,
    cursor="xterm"
)
name_entry.grid(
    row=0,
    column=1,
    padx=15,
    pady=12
)


surname_label = tk.Label(
    form_frame,
    text="Фамилия:",
    font=label_font,
    bg=WHITE,
    fg=TEXT,
    cursor="arrow"
)
surname_label.grid(
    row=1,
    column=0,
    sticky="w",
    pady=12
)


surname_entry = tk.Entry(
    form_frame,
    font=entry_font,
    width=30,
    relief="solid",
    bd=1,
    cursor="xterm"
)
surname_entry.grid(
    row=1,
    column=1,
    padx=15,
    pady=12
)


email_label = tk.Label(
    form_frame,
    text="Email:",
    font=label_font,
    bg=WHITE,
    fg=TEXT,
    cursor="arrow"
)
email_label.grid(
    row=2,
    column=0,
    sticky="w",
    pady=12
)


email_entry = tk.Entry(
    form_frame,
    font=entry_font,
    width=30,
    relief="solid",
    bd=1,
    cursor="xterm"
)
email_entry.grid(
    row=2,
    column=1,
    padx=15,
    pady=12
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=25)


register_button = tk.Button(
    buttons_frame,
    text="Зарегистрироваться",
    command=register,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=DARK_PURPLE,
    activeforeground=WHITE,
    padx=20,
    pady=10,
    relief="flat",
    cursor="hand2"
)
register_button.grid(
    row=0,
    column=0,
    padx=8
)

register_button.bind(
    "<Enter>",
    button_enter
)

register_button.bind(
    "<Leave>",
    button_leave
)


clear_button = tk.Button(
    buttons_frame,
    text="Очистить",
    command=clear_form,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    activebackground="#D5C5FA",
    activeforeground=TEXT,
    padx=20,
    pady=10,
    relief="flat",
    cursor="crosshair"
)
clear_button.grid(
    row=0,
    column=1,
    padx=8
)


status_label = tk.Label(
    root,
    text="Ожидание заполнения формы",
    font=("Arial", 10, "italic"),
    bg=BG,
    fg=TEXT,
    cursor="arrow"
)
status_label.pack(pady=5)


name_entry.focus_set()

root.mainloop()