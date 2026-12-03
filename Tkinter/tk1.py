import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Загрузка файлов")
root.geometry("600x500")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"
RED = "#D9534F"

root.configure(bg=BG)

progress_value = tk.DoubleVar(value=0)
speed_var = tk.IntVar(value=5)
speed_value = tk.StringVar(value="5")

loading = False

def update_speed(value):
    speed_value.set(str(int(float(value))))

def start_loading():
    global loading

    if progress_value.get() >= 100:
        return

    loading = True
    status_label.config(
        text=f"Загрузка: {int(progress_value.get())}%",
        fg=PURPLE
    )
    load_file()

def load_file():
    global loading

    if not loading:
        return

    current = progress_value.get()
    speed = speed_var.get()

    current += speed

    if current >= 100:
        current = 100
        progress_value.set(current)
        status_label.config(
            text="Загрузка завершена!",
            fg=GREEN
        )
        loading = False
        return

    progress_value.set(current)

    status_label.config(
        text=f"Загрузка: {int(current)}%",
        fg=PURPLE
    )

    root.after(300, load_file)

def stop_loading():
    global loading

    loading = False

    status_label.config(
        text=f"Загрузка остановлена: {int(progress_value.get())}%",
        fg=RED
    )

def reset_loading():
    global loading

    loading = False
    progress_value.set(0)

    status_label.config(
        text="Загрузка: 0%",
        fg=TEXT
    )

title = tk.Label(
    root,
    text="Загрузка файлов",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=25)

main_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=30,
    pady=25
)
main_frame.pack(padx=30, fill="x")

progress = ttk.Progressbar(
    main_frame,
    orient="horizontal",
    length=480,
    mode="determinate",
    variable=progress_value,
    maximum=100
)
progress.pack(pady=20)

status_label = tk.Label(
    main_frame,
    text="Загрузка: 0%",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
)
status_label.pack(pady=10)

speed_title = tk.Label(
    main_frame,
    text="Скорость загрузки:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
speed_title.pack(pady=(20, 5))

speed_scale = tk.Scale(
    main_frame,
    from_=1,
    to=10,
    orient="horizontal",
    variable=speed_var,
    command=update_speed,
    length=350,
    bg=WHITE,
    fg=TEXT,
    highlightthickness=0
)
speed_scale.pack()

speed_label = tk.Label(
    main_frame,
    textvariable=speed_value,
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE
)
speed_label.pack(pady=5)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=25)

start_button = tk.Button(
    buttons_frame,
    text="Начать",
    command=start_loading,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
start_button.grid(row=0, column=0, padx=5)

stop_button = tk.Button(
    buttons_frame,
    text="Остановить",
    command=stop_loading,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
stop_button.grid(row=0, column=1, padx=5)

reset_button = tk.Button(
    buttons_frame,
    text="Сбросить",
    command=reset_loading,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
reset_button.grid(row=0, column=2, padx=5)

root.mainloop()