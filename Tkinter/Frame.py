import tkinter as tk


root = tk.Tk()
root.title("Регистрация пользователя")
root.geometry("500x500")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
WHITE = "#FFFFFF"
TEXT = "#3F3A4A"
GREEN = "#4CAF7A"

root.config(bg=BG)


title_label = tk.Label(
    root,
    text="Регистрация пользователя",
    font=("Arial", 20, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.pack(pady=20)


personal_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=15,
    relief="solid",
    bd=1
)
personal_frame.pack(padx=30, pady=10, fill="x")

personal_title = tk.Label(
    personal_frame,
    text="Личные данные",
    font=("Arial", 13, "bold"),
    fg=PURPLE,
    bg=WHITE
)
personal_title.grid(row=0, column=0, columnspan=2, pady=5)

tk.Label(
    personal_frame,
    text="Имя:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=1, column=0, padx=10, pady=8, sticky="w")

name_entry = tk.Entry(
    personal_frame,
    font=("Arial", 11),
    width=30
)
name_entry.grid(row=1, column=1, padx=10, pady=8)


tk.Label(
    personal_frame,
    text="Фамилия:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=2, column=0, padx=10, pady=8, sticky="w")

surname_entry = tk.Entry(
    personal_frame,
    font=("Arial", 11),
    width=30
)
surname_entry.grid(row=2, column=1, padx=10, pady=8)


contact_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=15,
    relief="solid",
    bd=1
)
contact_frame.pack(padx=30, pady=10, fill="x")

contact_title = tk.Label(
    contact_frame,
    text="Контактные данные",
    font=("Arial", 13, "bold"),
    fg=PURPLE,
    bg=WHITE
)
contact_title.grid(row=0, column=0, columnspan=2, pady=5)

tk.Label(
    contact_frame,
    text="Email:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=1, column=0, padx=10, pady=8, sticky="w")

email_entry = tk.Entry(
    contact_frame,
    font=("Arial", 11),
    width=30
)
email_entry.grid(row=1, column=1, padx=10, pady=8)


tk.Label(
    contact_frame,
    text="Телефон:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=2, column=0, padx=10, pady=8, sticky="w")

phone_entry = tk.Entry(
    contact_frame,
    font=("Arial", 11),
    width=30
)
phone_entry.grid(row=2, column=1, padx=10, pady=8)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    fg=TEXT,
    bg=BG,
    justify="left"
)
result_label.pack(pady=10)


def register():
    name = name_entry.get()
    surname = surname_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    result = (
        f"Регистрация выполнена!\n\n"
        f"Имя: {name}\n"
        f"Фамилия: {surname}\n"
        f"Email: {email}\n"
        f"Телефон: {phone}"
    )

    result_label.config(
        text=result,
        fg=GREEN
    )


register_button = tk.Button(
    root,
    text="Зарегистрироваться",
    command=register,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=8
)
register_button.pack(pady=5)


root.mainloop()