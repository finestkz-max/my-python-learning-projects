import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Панель управления")
root.geometry("600x550")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
DARK_PURPLE = "#493078"
LIGHT_PURPLE = "#E9DFFF"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"
RED = "#D9534F"
TEXT = "#3F3A4A"

root.configure(bg=BG)

style = ttk.Style(root)
style.theme_use("clam")

style.configure(
    "Title.TLabel",
    font=("Arial", 22, "bold"),
    background=BG,
    foreground=DARK_PURPLE
)

style.configure(
    "Info.TLabel",
    font=("Arial", 13),
    background=WHITE,
    foreground=TEXT,
    padding=15
)

style.configure(
    "Action.TButton",
    font=("Arial", 12, "bold"),
    background=PURPLE,
    foreground=WHITE,
    padding=12,
    borderwidth=0
)

style.map(
    "Action.TButton",
    background=[
        ("active", DARK_PURPLE),
        ("pressed", DARK_PURPLE)
    ],
    foreground=[
        ("disabled", "#CCCCCC")
    ]
)

style.configure(
    "Danger.TButton",
    font=("Arial", 11, "bold"),
    background=RED,
    foreground=WHITE,
    padding=10,
    borderwidth=0
)

style.map(
    "Danger.TButton",
    background=[
        ("active", "#B52B27"),
        ("pressed", "#92201D")
    ]
)


def start_system():
    status_label.config(
        text="Статус: Система работает",
        foreground=GREEN
    )


def stop_system():
    status_label.config(
        text="Статус: Система остановлена",
        foreground=RED
    )


def restart_system():
    status_label.config(
        text="Статус: Перезапуск системы...",
        foreground=PURPLE
    )

    root.after(1500, start_system)


def delete_data():
    answer = messagebox.askyesno(
        "Удаление данных",
        "Вы действительно хотите удалить данные?"
    )

    if answer:
        status_label.config(
            text="Статус: Данные удалены",
            foreground=RED
        )

        messagebox.showinfo(
            "Результат",
            "Данные удалены."
        )


title_label = ttk.Label(
    root,
    text="ПАНЕЛЬ УПРАВЛЕНИЯ",
    style="Title.TLabel"
)
title_label.pack(pady=30)

main_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=30,
    pady=25
)
main_frame.pack(
    padx=40,
    fill="x"
)

status_label = ttk.Label(
    main_frame,
    text="Статус: Система работает",
    style="Info.TLabel"
)
status_label.pack(
    fill="x",
    pady=(5, 25)
)

start_button = ttk.Button(
    main_frame,
    text="Запустить",
    style="Action.TButton",
    command=start_system
)
start_button.pack(
    fill="x",
    pady=7
)

stop_button = ttk.Button(
    main_frame,
    text="Остановить",
    style="Action.TButton",
    command=stop_system
)
stop_button.pack(
    fill="x",
    pady=7
)

restart_button = ttk.Button(
    main_frame,
    text="Перезапустить",
    style="Action.TButton",
    command=restart_system
)
restart_button.pack(
    fill="x",
    pady=7
)

danger_button = ttk.Button(
    root,
    text="Удалить данные",
    style="Danger.TButton",
    command=delete_data
)
danger_button.pack(pady=25)

footer_label = tk.Label(
    root,
    text="Система управления • Версия 1.0",
    font=("Arial", 10, "italic"),
    bg=BG,
    fg=TEXT
)
footer_label.pack(pady=5)

root.mainloop()