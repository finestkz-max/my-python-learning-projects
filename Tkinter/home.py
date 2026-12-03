import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Калькулятор комнаты")
root.geometry("600x650")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)

length_var = tk.StringVar(value="5")
width_var = tk.StringVar(value="4")
height_var = tk.StringVar(value="3")
windows_var = tk.StringVar(value="2")
doors_var = tk.StringVar(value="1")
reserve_var = tk.IntVar(value=15)

reserve_value = tk.StringVar(value="15%")

def update_reserve(value):
    reserve_value.set(f"{int(float(value))}%")

def calculate():
    length = float(length_var.get())
    width = float(width_var.get())
    height = float(height_var.get())
    windows = int(windows_var.get())
    doors = int(doors_var.get())
    reserve = reserve_var.get()

    floor_area = length * width

    wall_area = 2 * (length + width) * height

    volume = length * width * height

    reserve_area = floor_area * (1 + reserve / 100)

    result.config(
        text=f"Площадь пола: {floor_area:.2f} м²\n"
             f"Площадь стен: {wall_area:.2f} м²\n"
             f"Объём помещения: {volume:.2f} м³\n"
             f"Окон: {windows}\n"
             f"Дверей: {doors}\n"
             f"Запас материалов: {reserve}%\n"
             f"Площадь с учётом запаса: {reserve_area:.2f} м²",
        fg=GREEN
    )

title = tk.Label(
    root,
    text="Калькулятор комнаты",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=25)

main_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=30,
    pady=20
)
main_frame.pack(padx=30, fill="x")

length_label = tk.Label(
    main_frame,
    text="Длина комнаты, м:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
length_label.grid(row=0, column=0, sticky="w", pady=8)

length_spinbox = ttk.Spinbox(
    main_frame,
    from_=1,
    to=100,
    textvariable=length_var,
    width=12
)
length_spinbox.grid(row=0, column=1, padx=20)

width_label = tk.Label(
    main_frame,
    text="Ширина комнаты, м:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
width_label.grid(row=1, column=0, sticky="w", pady=8)

width_spinbox = ttk.Spinbox(
    main_frame,
    from_=1,
    to=100,
    textvariable=width_var,
    width=12
)
width_spinbox.grid(row=1, column=1, padx=20)

height_label = tk.Label(
    main_frame,
    text="Высота комнаты, м:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
height_label.grid(row=2, column=0, sticky="w", pady=8)

height_spinbox = ttk.Spinbox(
    main_frame,
    from_=1,
    to=20,
    textvariable=height_var,
    width=12
)
height_spinbox.grid(row=2, column=1, padx=20)

windows_label = tk.Label(
    main_frame,
    text="Количество окон:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
windows_label.grid(row=3, column=0, sticky="w", pady=8)

windows_spinbox = ttk.Spinbox(
    main_frame,
    from_=0,
    to=20,
    textvariable=windows_var,
    width=12
)
windows_spinbox.grid(row=3, column=1, padx=20)

doors_label = tk.Label(
    main_frame,
    text="Количество дверей:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
doors_label.grid(row=4, column=0, sticky="w", pady=8)

doors_spinbox = ttk.Spinbox(
    main_frame,
    from_=0,
    to=20,
    textvariable=doors_var,
    width=12
)
doors_spinbox.grid(row=4, column=1, padx=20)

reserve_label = tk.Label(
    main_frame,
    text="Запас материалов:",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
reserve_label.grid(row=5, column=0, sticky="w", pady=15)

reserve_scale = tk.Scale(
    main_frame,
    from_=0,
    to=30,
    orient="horizontal",
    variable=reserve_var,
    command=update_reserve,
    length=220,
    bg=WHITE,
    fg=TEXT,
    highlightthickness=0
)
reserve_scale.grid(row=5, column=1, sticky="w")

reserve_percent = tk.Label(
    main_frame,
    textvariable=reserve_value,
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=PURPLE
)
reserve_percent.grid(row=5, column=2)

calculate_button = tk.Button(
    root,
    text="Рассчитать",
    command=calculate,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#58399A",
    activeforeground=WHITE,
    padx=35,
    pady=10,
    relief="flat",
    cursor="hand2"
)
calculate_button.pack(pady=25)

result_title = tk.Label(
    root,
    text="Результат",
    font=("Arial", 15, "bold"),
    bg=BG,
    fg=PURPLE
)
result_title.pack()

result = tk.Label(
    root,
    text="Введите параметры и нажмите «Рассчитать»",
    font=("Arial", 12),
    bg=BG,
    fg=TEXT,
    justify="left"
)
result.pack(pady=10)

root.mainloop()