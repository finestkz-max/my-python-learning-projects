import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Менеджер загрузок")
root.geometry("650x550")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"
RED = "#D9534F"

root.configure(bg=BG)

progress_1 = tk.DoubleVar(value=0)
progress_2 = tk.DoubleVar(value=0)
progress_3 = tk.DoubleVar(value=0)

speed_var = tk.IntVar(value=5)
speed_value = tk.StringVar(value="5")

loading = False


def update_speed(value):
    speed_value.set(str(int(float(value))))


def update_progress():
    global loading

    if not loading:
        return

    speed = speed_var.get()

    value_1 = progress_1.get()
    value_2 = progress_2.get()
    value_3 = progress_3.get()

    if value_1 < 100:
        value_1 += 2 * speed / 5

    if value_2 < 100:
        value_2 += 1 * speed / 5

    if value_3 < 100:
        value_3 += 3 * speed / 5

    if value_1 > 100:
        value_1 = 100

    if value_2 > 100:
        value_2 = 100

    if value_3 > 100:
        value_3 = 100

    progress_1.set(value_1)
    progress_2.set(value_2)
    progress_3.set(value_3)

    label_1.config(text=f"{int(value_1)}%")
    label_2.config(text=f"{int(value_2)}%")
    label_3.config(text=f"{int(value_3)}%")

    if value_1 >= 100 and value_2 >= 100 and value_3 >= 100:
        loading = False
        status_label.config(
            text="Все файлы загружены!",
            fg=GREEN
        )
        return

    root.after(300, update_progress)


def start_all():
    global loading

    if (
        progress_1.get() >= 100
        and progress_2.get() >= 100
        and progress_3.get() >= 100
    ):
        return

    loading = True
    status_label.config(
        text="Загрузка файлов...",
        fg=PURPLE
    )

    update_progress()


def stop_loading():
    global loading

    loading = False

    status_label.config(
        text="Загрузка остановлена",
        fg=RED
    )


def reset_loading():
    global loading

    loading = False

    progress_1.set(0)
    progress_2.set(0)
    progress_3.set(0)

    label_1.config(text="0%")
    label_2.config(text="0%")
    label_3.config(text="0%")

    status_label.config(
        text="Готово к загрузке",
        fg=TEXT
    )


title = tk.Label(
    root,
    text="Менеджер загрузок",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=25)

files_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=30,
    pady=25
)
files_frame.pack(padx=30, fill="x")

file_1_label = tk.Label(
    files_frame,
    text="file_1.zip",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
file_1_label.grid(row=0, column=0, sticky="w", pady=12)

progressbar_1 = ttk.Progressbar(
    files_frame,
    orient="horizontal",
    length=350,
    mode="determinate",
    maximum=100,
    variable=progress_1
)
progressbar_1.grid(row=0, column=1, padx=15)

label_1 = tk.Label(
    files_frame,
    text="0%",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=5
)
label_1.grid(row=0, column=2)

file_2_label = tk.Label(
    files_frame,
    text="file_2.zip",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
file_2_label.grid(row=1, column=0, sticky="w", pady=12)

progressbar_2 = ttk.Progressbar(
    files_frame,
    orient="horizontal",
    length=350,
    mode="determinate",
    maximum=100,
    variable=progress_2
)
progressbar_2.grid(row=1, column=1, padx=15)

label_2 = tk.Label(
    files_frame,
    text="0%",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=5
)
label_2.grid(row=1, column=2)

file_3_label = tk.Label(
    files_frame,
    text="file_3.zip",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
file_3_label.grid(row=2, column=0, sticky="w", pady=12)

progressbar_3 = ttk.Progressbar(
    files_frame,
    orient="horizontal",
    length=350,
    mode="determinate",
    maximum=100,
    variable=progress_3
)
progressbar_3.grid(row=2, column=1, padx=15)

label_3 = tk.Label(
    files_frame,
    text="0%",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=PURPLE,
    width=5
)
label_3.grid(row=2, column=2)

speed_label = tk.Label(
    root,
    text="Скорость загрузки:",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
)
speed_label.pack(pady=(20, 5))

speed_scale = tk.Scale(
    root,
    from_=1,
    to=10,
    orient="horizontal",
    variable=speed_var,
    command=update_speed,
    length=300,
    bg=BG,
    fg=TEXT,
    highlightthickness=0
)
speed_scale.pack()

speed_number = tk.Label(
    root,
    textvariable=speed_value,
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=PURPLE
)
speed_number.pack(pady=5)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=20)

start_button = tk.Button(
    buttons_frame,
    text="Запустить все",
    command=start_all,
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

status_label = tk.Label(
    root,
    text="Готово к загрузке",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
)
status_label.pack()

root.mainloop()