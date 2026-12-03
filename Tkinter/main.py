import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Регистрация на мероприятие")
root.geometry("700x850+200+20")
root.resizable(True, True)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF7A"
RED = "#D9536F"
PINK = "#FFE4EC"
GRAY = "#E8E8E8"

root.config(bg=BG)

fio_var = tk.StringVar()
email_var = tk.StringVar()
age_var = tk.StringVar()

direction_var = tk.StringVar(value="")

news_var = tk.BooleanVar(value=False)
notifications_var = tk.BooleanVar(value=False)
lottery_var = tk.BooleanVar(value=False)

format_var = tk.StringVar(value="Онлайн")
days_var = tk.StringVar(value="1")
cost_var = tk.StringVar(value="Стоимость: 5000 ₸")

title_label = tk.Label(
    root,
    text="РЕГИСТРАЦИЯ НА МЕРОПРИЯТИЕ",
    font=("Arial", 20, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.place(x=150, y=20)


tk.Label(
    root,
    text="ФИО:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=1, column=0, padx=30, pady=(80, 10), sticky="w")

fio_entry = tk.Entry(
    root,
    textvariable=fio_var,
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT,
    relief="solid",
    width=40
)
fio_entry.grid(row=1, column=1, padx=10, pady=(80, 10))


tk.Label(
    root,
    text="Email:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=2, column=0, padx=30, pady=10, sticky="w")

email_entry = tk.Entry(
    root,
    textvariable=email_var,
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT,
    relief="solid",
    width=40
)
email_entry.grid(row=2, column=1, padx=10, pady=10)


tk.Label(
    root,
    text="Возраст:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=3, column=0, padx=30, pady=10, sticky="w")

age_entry = tk.Entry(
    root,
    textvariable=age_var,
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT,
    relief="solid",
    width=40
)
age_entry.grid(row=3, column=1, padx=10, pady=10)


tk.Label(
    root,
    text="Направление:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=4, column=0, padx=30, pady=15, sticky="nw")

directions = [
    "Python",
    "Web-разработка",
    "Data Science",
    "Кибербезопасность"
]

for i, direction in enumerate(directions):
    tk.Radiobutton(
        root,
        text=direction,
        variable=direction_var,
        value=direction,
        font=("Arial", 11),
        fg=TEXT,
        bg=BG,
        activebackground=BG,
        selectcolor=LIGHT_PURPLE
    ).grid(row=4 + i // 2, column=1 + i % 2, padx=10, pady=5, sticky="w")


tk.Label(
    root,
    text="Дополнительно:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=7, column=0, padx=30, pady=15, sticky="nw")

tk.Checkbutton(
    root,
    text="Получать новости",
    variable=news_var,
    font=("Arial", 11),
    fg=TEXT,
    bg=BG,
    activebackground=BG,
    selectcolor=LIGHT_PURPLE
).grid(row=7, column=1, padx=10, pady=5, sticky="w")

tk.Checkbutton(
    root,
    text="Получать уведомления",
    variable=notifications_var,
    font=("Arial", 11),
    fg=TEXT,
    bg=BG,
    activebackground=BG,
    selectcolor=LIGHT_PURPLE
).grid(row=8, column=1, padx=10, pady=5, sticky="w")

tk.Checkbutton(
    root,
    text="Участвовать в розыгрыше",
    variable=lottery_var,
    font=("Arial", 11),
    fg=TEXT,
    bg=BG,
    activebackground=BG,
    selectcolor=LIGHT_PURPLE
).grid(row=9, column=1, padx=10, pady=5, sticky="w")


tk.Label(
    root,
    text="Формат участия:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=10, column=0, padx=30, pady=15, sticky="w")

formats = [
    "Онлайн",
    "Очно",
    "Гибрид"
]

for i, fmt in enumerate(formats):
    tk.Radiobutton(
        root,
        text=fmt,
        variable=format_var,
        value=fmt,
        font=("Arial", 11),
        fg=TEXT,
        bg=BG,
        activebackground=BG,
        selectcolor=LIGHT_PURPLE,
        command=lambda: calculate_cost()
    ).grid(row=10, column=1 + i, padx=5, pady=10, sticky="w")


tk.Label(
    root,
    text="Количество дней:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
).grid(row=11, column=0, padx=30, pady=10, sticky="w")

days_entry = tk.Entry(
    root,
    textvariable=days_var,
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT,
    relief="solid",
    width=10
)
days_entry.grid(row=11, column=1, padx=10, pady=10, sticky="w")


cost_label = tk.Label(
    root,
    textvariable=cost_var,
    font=("Arial", 13, "bold"),
    fg=PURPLE,
    bg=LIGHT_PURPLE,
    padx=10,
    pady=8
)
cost_label.grid(row=12, column=0, columnspan=3, pady=15)


status_label = tk.Label(
    root,
    text="Статус: заполните данные",
    font=("Arial", 11, "italic"),
    fg=PURPLE,
    bg=BG
)
status_label.grid(row=13, column=0, columnspan=3, pady=10)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE,
    justify="left",
    anchor="w",
    padx=15,
    pady=15,
    width=65,
    height=8,
    relief="solid"
)
result_label.grid(row=14, column=0, columnspan=3, padx=30, pady=10)


def calculate_cost():
    try:
        days = int(days_var.get())

        if days <= 0:
            raise ValueError

        prices = {
            "Онлайн": 5000,
            "Очно": 10000,
            "Гибрид": 7500
        }

        price = prices[format_var.get()]
        total = price * days

        cost_var.set(f"Стоимость: {total} ₸")

    except ValueError:
        cost_var.set("Стоимость: ошибка")


def register():
    fio = fio_var.get().strip()
    email = email_var.get().strip()
    age = age_var.get().strip()
    direction = direction_var.get()

    if not fio:
        status_label.config(
            text="Статус: обнаружена ошибка",
            fg=RED
        )
        messagebox.showerror("Ошибка", "Введите ФИО")
        return

    if "@" not in email:
        status_label.config(
            text="Статус: обнаружена ошибка",
            fg=RED
        )
        messagebox.showerror("Ошибка", "Введите корректный Email")
        return

    try:
        age_number = int(age)

        if age_number <= 0:
            raise ValueError

    except ValueError:
        status_label.config(
            text="Статус: обнаружена ошибка",
            fg=RED
        )
        messagebox.showerror("Ошибка", "Возраст должен быть положительным числом")
        return

    if not direction:
        status_label.config(
            text="Статус: обнаружена ошибка",
            fg=RED
        )
        messagebox.showerror("Ошибка", "Выберите направление")
        return

    calculate_cost()

    result = (
        f"Регистрация выполнена успешно!\n\n"
        f"ФИО: {fio}\n"
        f"Email: {email}\n"
        f"Возраст: {age_number}\n"
        f"Направление: {direction}\n"
        f"Формат: {format_var.get()}\n"
        f"Дней: {days_var.get()}\n"
        f"{cost_var.get()}"
    )

    result_label.config(
        text=result,
        bg="#E8F8EF"
    )

    status_label.config(
        text="Статус: регистрация выполнена",
        fg=GREEN
    )


def clear():
    fio_var.set("")
    email_var.set("")
    age_var.set("")
    direction_var.set("")

    news_var.set(False)
    notifications_var.set(False)
    lottery_var.set(False)

    format_var.set("Онлайн")
    days_var.set("1")

    cost_var.set("Стоимость: 5000 ₸")

    result_label.config(
        text="",
        bg=WHITE
    )

    status_label.config(
        text="Статус: заполните данные",
        fg=PURPLE
    )


def exit_program():
    root.destroy()


tk.Button(
    root,
    text="✓ Зарегистрироваться",
    command=register,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=15,
    pady=8
).grid(row=15, column=0, padx=10, pady=20)

tk.Button(
    root,
    text="↻ Очистить",
    command=clear,
    font=("Arial", 11, "bold"),
    bg=PINK,
    fg=TEXT,
    activebackground="#FFD0DD",
    relief="flat",
    padx=15,
    pady=8
).grid(row=15, column=1, padx=10, pady=20)

tk.Button(
    root,
    text="✕ Выход",
    command=exit_program,
    font=("Arial", 11, "bold"),
    bg=GRAY,
    fg=TEXT,
    activebackground="#D5D5D5",
    relief="flat",
    padx=15,
    pady=8
).grid(row=15, column=2, padx=10, pady=20)


root.bind("<Return>", lambda event: register())
root.bind("<Escape>", lambda event: clear())

root.protocol("WM_DELETE_WINDOW", exit_program)

root.mainloop()