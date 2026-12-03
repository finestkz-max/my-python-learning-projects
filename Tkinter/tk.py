import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Настройки пользователя")
root.geometry("600x600")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)

font_size_var = tk.IntVar(value=16)
volume_var = tk.IntVar(value=50)
age_var = tk.IntVar(value=25)
language_var = tk.StringVar(value="Python")

def update_values(*args):
    font_value.config(text=str(font_size_var.get()))
    volume_value.config(text=str(volume_var.get()))

    summary.config(
        text=f"Размер шрифта: {font_size_var.get()}\n"
             f"Громкость: {volume_var.get()}\n"
             f"Возраст: {age_var.get()}\n"
             f"Язык: {language_var.get()}"
    )

def apply_settings():
    result.config(
        text=f"Настройки применены:\n"
             f"Размер шрифта: {font_size_var.get()}\n"
             f"Громкость: {volume_var.get()}\n"
             f"Возраст: {age_var.get()}\n"
             f"Язык программирования: {language_var.get()}",
        fg=GREEN
    )

title = tk.Label(
    root,
    text="Настройки пользователя",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=25)

settings_frame = tk.Frame(root, bg=WHITE, padx=25, pady=20)
settings_frame.pack(padx=30, fill="x")

font_label = tk.Label(
    settings_frame,
    text="Размер шрифта:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
font_label.grid(row=0, column=0, sticky="w", pady=10)

font_scale = tk.Scale(
    settings_frame,
    from_=10,
    to=30,
    orient="horizontal",
    variable=font_size_var,
    command=update_values,
    length=300,
    bg=WHITE,
    fg=TEXT,
    highlightthickness=0
)
font_scale.grid(row=0, column=1, padx=10)

font_value = tk.Label(
    settings_frame,
    text="16",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=4
)
font_value.grid(row=0, column=2)

volume_label = tk.Label(
    settings_frame,
    text="Громкость:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
volume_label.grid(row=1, column=0, sticky="w", pady=10)

volume_scale = tk.Scale(
    settings_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_var,
    command=update_values,
    length=300,
    bg=WHITE,
    fg=TEXT,
    highlightthickness=0
)
volume_scale.grid(row=1, column=1, padx=10)

volume_value = tk.Label(
    settings_frame,
    text="50",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=4
)
volume_value.grid(row=1, column=2)

age_label = tk.Label(
    settings_frame,
    text="Возраст:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
age_label.grid(row=2, column=0, sticky="w", pady=10)

age_spinbox = ttk.Spinbox(
    settings_frame,
    from_=10,
    to=100,
    textvariable=age_var,
    width=10
)
age_spinbox.grid(row=2, column=1, sticky="w", padx=10)

language_label = tk.Label(
    settings_frame,
    text="Язык программирования:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
language_label.grid(row=3, column=0, sticky="w", pady=10)

language_spinbox = ttk.Spinbox(
    settings_frame,
    values=("Python", "JavaScript", "C#", "Java", "C++"),
    textvariable=language_var,
    state="readonly",
    width=15
)
language_spinbox.grid(row=3, column=1, sticky="w", padx=10)

font_size_var.trace_add("write", update_values)
volume_var.trace_add("write", update_values)
age_var.trace_add("write", update_values)
language_var.trace_add("write", update_values)

summary_title = tk.Label(
    root,
    text="Текущие настройки",
    font=("Arial", 14, "bold"),
    bg=BG,
    fg=PURPLE
)
summary_title.pack(pady=(20, 5))

summary = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg=BG,
    fg=TEXT,
    justify="left"
)
summary.pack()

apply_button = tk.Button(
    root,
    text="Применить",
    command=apply_settings,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#58399A",
    activeforeground=WHITE,
    padx=30,
    pady=8,
    relief="flat",
    cursor="hand2"
)
apply_button.pack(pady=20)

result = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg=BG,
    justify="left"
)
result.pack()

update_values()

root.mainloop()