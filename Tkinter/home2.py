import tkinter as tk
from tkinter import ttk, messagebox
import socket

root = tk.Tk()
root.title("Мой компьютер")
root.geometry("700x600")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)

volume_var = tk.IntVar(value=50)
brightness_var = tk.IntVar(value=50)
font_size_var = tk.IntVar(value=14)
language_var = tk.StringVar(value="Python")

system_progress = tk.DoubleVar(value=0)


def check_system():
    check_button.config(state="disabled")
    system_progress.set(0)
    system_status.config(text="Проверка системы...")

    check_progress()


def check_progress():
    value = system_progress.get()

    if value < 100:
        value += 5
        system_progress.set(value)
        root.after(100, check_progress)
    else:
        system_status.config(
            text="Система проверена",
            fg=GREEN
        )
        check_button.config(state="normal")


def reset_settings():
    volume_var.set(50)
    brightness_var.set(50)
    font_size_var.set(14)
    language_var.set("Python")

    volume_value.config(text="50")
    brightness_value.config(text="50")
    font_value.config(text="14")


def update_volume(value):
    volume_value.config(text=str(int(float(value))))


def update_brightness(value):
    brightness_value.config(text=str(int(float(value))))


def update_font(*args):
    font_value.config(text=str(font_size_var.get()))


def new_session():
    system_status.config(
        text="Новая сессия создана",
        fg=PURPLE
    )


def show_about():
    messagebox.showinfo(
        "О программе",
        "Мой компьютер\n\nВерсия: 1.0\nРазработчик: Aizhan\nГод: 2026"
    )


def start_work():
    status_label.config(
        text="Статус: Работа выполняется",
        fg=PURPLE
    )


def show_user_settings():
    notebook.select(settings_tab)


def update_settings_info(*args):
    settings_info.config(
        text=f"Громкость: {volume_var.get()}\n"
             f"Яркость: {brightness_var.get()}\n"
             f"Размер шрифта: {font_size_var.get()}\n"
             f"Язык: {language_var.get()}"
    )


volume_var.trace_add("write", update_settings_info)
brightness_var.trace_add("write", update_settings_info)
font_size_var.trace_add("write", update_settings_info)
language_var.trace_add("write", update_settings_info)

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(
    label="Новое",
    command=new_session
)
file_menu.add_separator()
file_menu.add_command(
    label="Выход",
    command=root.destroy
)

settings_menu = tk.Menu(menu_bar, tearoff=0)
settings_menu.add_command(
    label="Сбросить настройки",
    command=reset_settings
)
settings_menu.add_command(
    label="Настройки пользователя",
    command=show_user_settings
)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(
    label="О программе",
    command=show_about
)

menu_bar.add_cascade(
    label="Файл",
    menu=file_menu
)
menu_bar.add_cascade(
    label="Настройки",
    menu=settings_menu
)
menu_bar.add_cascade(
    label="Помощь",
    menu=help_menu
)

root.config(menu=menu_bar)

title = tk.Label(
    root,
    text="Мой компьютер",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)

notebook = ttk.Notebook(root)
notebook.pack(
    padx=30,
    pady=10,
    fill="both",
    expand=True
)

system_tab = tk.Frame(
    notebook,
    bg=WHITE
)

settings_tab = tk.Frame(
    notebook,
    bg=WHITE
)

info_tab = tk.Frame(
    notebook,
    bg=WHITE
)

notebook.add(
    system_tab,
    text="Система"
)

notebook.add(
    settings_tab,
    text="Настройки"
)

notebook.add(
    info_tab,
    text="Информация"
)

system_title = tk.Label(
    system_tab,
    text="Информация о системе",
    font=("Arial", 17, "bold"),
    bg=WHITE,
    fg=PURPLE
)
system_title.pack(pady=25)

computer_name = tk.Label(
    system_tab,
    text="Имя компьютера: MyPC",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT
)
computer_name.pack(pady=8)

user_name = tk.Label(
    system_tab,
    text="Пользователь: Admin",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT
)
user_name.pack(pady=8)

system_status = tk.Label(
    system_tab,
    text="Статус: Работает",
    font=("Arial", 13),
    bg=WHITE,
    fg=GREEN
)
system_status.pack(pady=8)

system_progressbar = ttk.Progressbar(
    system_tab,
    orient="horizontal",
    length=400,
    mode="determinate",
    variable=system_progress,
    maximum=100
)
system_progressbar.pack(pady=25)

check_button = tk.Button(
    system_tab,
    text="Проверить систему",
    command=check_system,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=25,
    pady=10,
    relief="flat",
    cursor="hand2"
)
check_button.pack()

settings_title = tk.Label(
    settings_tab,
    text="Настройки пользователя",
    font=("Arial", 17, "bold"),
    bg=WHITE,
    fg=PURPLE
)
settings_title.pack(pady=20)

volume_frame = tk.Frame(
    settings_tab,
    bg=WHITE
)
volume_frame.pack(pady=5)

volume_label = tk.Label(
    volume_frame,
    text="Громкость:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
volume_label.grid(row=0, column=0)

volume_scale = tk.Scale(
    volume_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_var,
    command=update_volume,
    length=300,
    bg=WHITE,
    highlightthickness=0
)
volume_scale.grid(row=0, column=1, padx=10)

volume_value = tk.Label(
    volume_frame,
    text="50",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=4
)
volume_value.grid(row=0, column=2)

brightness_frame = tk.Frame(
    settings_tab,
    bg=WHITE
)
brightness_frame.pack(pady=5)

brightness_label = tk.Label(
    brightness_frame,
    text="Яркость:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
brightness_label.grid(row=0, column=0)

brightness_scale = tk.Scale(
    brightness_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=brightness_var,
    command=update_brightness,
    length=300,
    bg=WHITE,
    highlightthickness=0
)
brightness_scale.grid(row=0, column=1, padx=10)

brightness_value = tk.Label(
    brightness_frame,
    text="50",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=4
)
brightness_value.grid(row=0, column=2)

font_frame = tk.Frame(
    settings_tab,
    bg=WHITE
)
font_frame.pack(pady=10)

font_label = tk.Label(
    font_frame,
    text="Размер шрифта:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
font_label.grid(row=0, column=0)

font_spinbox = ttk.Spinbox(
    font_frame,
    from_=10,
    to=30,
    textvariable=font_size_var,
    width=10
)
font_spinbox.grid(row=0, column=1, padx=20)

font_value = tk.Label(
    font_frame,
    text="14",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE
)
font_value.grid(row=0, column=2)

language_frame = tk.Frame(
    settings_tab,
    bg=WHITE
)
language_frame.pack(pady=10)

language_label = tk.Label(
    language_frame,
    text="Язык:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
language_label.grid(row=0, column=0)

language_spinbox = ttk.Spinbox(
    language_frame,
    values=("Python", "JavaScript", "C#", "Java", "C++"),
    textvariable=language_var,
    state="readonly",
    width=15
)
language_spinbox.grid(row=0, column=1, padx=20)

settings_info = tk.Label(
    settings_tab,
    text="",
    font=("Arial", 11),
    bg=WHITE,
    fg=TEXT,
    justify="left"
)
settings_info.pack(pady=15)

update_font()
update_settings_info()

main_tab = tk.Frame(
    notebook,
    bg=WHITE
)

notebook.insert(
    0,
    main_tab,
    text="Основная"
)

welcome_label = tk.Label(
    main_tab,
    text="Добро пожаловать!",
    font=("Arial", 20, "bold"),
    bg=WHITE,
    fg=PURPLE
)
welcome_label.pack(pady=35)

status_label = tk.Label(
    main_tab,
    text="Статус: Готов",
    font=("Arial", 14),
    bg=WHITE,
    fg=GREEN
)
status_label.pack(pady=15)

start_button = tk.Button(
    main_tab,
    text="Начать работу",
    command=start_work,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=30,
    pady=10,
    relief="flat",
    cursor="hand2"
)
start_button.pack(pady=20)

info_title = tk.Label(
    info_tab,
    text="Мой компьютер",
    font=("Arial", 22, "bold"),
    bg=WHITE,
    fg=PURPLE
)
info_title.pack(pady=35)

info_text = tk.Label(
    info_tab,
    text="Версия: 1.0\n\nРазработчик: Aizhan\n\nГод: 2026",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT,
    justify="left"
)
info_text.pack()

root.mainloop()