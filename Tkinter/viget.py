import tkinter as tk
from tkinter import ttk
from datetime import datetime

root = tk.Tk()
root.title("Простой текстовый редактор")
root.geometry("700x550")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)


def add_text():
    text.insert(
        tk.END,
        "Python — отличный язык программирования!\n"
        "Tkinter позволяет создавать графические приложения.\n"
    )


def get_text():
    content = text.get("1.0", tk.END).strip()

    if content:
        result_label.config(
            text=f"Содержимое Text:\n{content}",
            fg=TEXT
        )
    else:
        result_label.config(
            text="Текстовое поле пустое.",
            fg=TEXT
        )


def clear_text():
    text.delete("1.0", tk.END)
    result_label.config(text="")


def replace_first_line():
    text.replace(
        "1.0",
        "1.end",
        "Я изучаю Tkinter!"
    )


def add_date():
    current_date = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    text.insert(
        tk.END,
        f"\n{current_date}\n"
    )


title = tk.Label(
    root,
    text="Простой текстовый редактор",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)

text_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
text_frame.pack(padx=30, fill="both")

text = tk.Text(
    text_frame,
    width=40,
    height=15,
    font=("Arial", 12),
    wrap="word"
)
text.grid(row=0, column=0)

scrollbar = ttk.Scrollbar(
    text_frame,
    orient="vertical",
    command=text.yview
)
scrollbar.grid(row=0, column=1, sticky="ns")

text.config(
    yscrollcommand=scrollbar.set
)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=15)

add_button = tk.Button(
    buttons_frame,
    text="Добавить текст",
    command=add_text,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=12,
    pady=7,
    relief="flat",
    cursor="hand2"
)
add_button.grid(row=0, column=0, padx=4)

get_button = tk.Button(
    buttons_frame,
    text="Получить текст",
    command=get_text,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=12,
    pady=7,
    relief="flat",
    cursor="hand2"
)
get_button.grid(row=0, column=1, padx=4)

clear_button = tk.Button(
    buttons_frame,
    text="Очистить",
    command=clear_text,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=12,
    pady=7,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(row=0, column=2, padx=4)

replace_button = tk.Button(
    buttons_frame,
    text="Заменить",
    command=replace_first_line,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=12,
    pady=7,
    relief="flat",
    cursor="hand2"
)
replace_button.grid(row=0, column=3, padx=4)

date_button = tk.Button(
    buttons_frame,
    text="Добавить дату",
    command=add_date,
    font=("Arial", 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=12,
    pady=7,
    relief="flat",
    cursor="hand2"
)
date_button.grid(row=0, column=4, padx=4)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    bg=BG,
    fg=TEXT,
    justify="left",
    anchor="w"
)
result_label.pack(
    padx=30,
    pady=5,
    fill="x"
)

root.mainloop()