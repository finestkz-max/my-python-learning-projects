import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.title("Планировщик учебных занятий")
root.geometry("750x600")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
WHITE = "#FFFFFF"
TEXT = "#3F3A4A"
GREEN = "#4CAF7A"
RED = "#D9536F"

root.config(bg=BG)


title_label = tk.Label(
    root,
    text="📚 Расписание занятий",
    font=("Arial", 22, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.pack(pady=20)


days = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота"
]


schedule = {
    "Понедельник": [
        "09:00 — Python",
        "11:00 — Базы данных",
        "14:00 — Django"
    ],
    "Вторник": [
        "10:00 — HTML и CSS",
        "13:00 — JavaScript"
    ],
    "Среда": [
        "09:00 — Python",
        "12:00 — SQL"
    ],
    "Четверг": [
        "10:00 — Django",
        "14:00 — API"
    ],
    "Пятница": [
        "09:00 — Автотестирование",
        "12:00 — Git"
    ],
    "Суббота": [
        "11:00 — Практика Python"
    ]
}


main_frame = tk.Frame(
    root,
    bg=BG
)
main_frame.pack(padx=25)


day_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=20,
    pady=15,
    relief="solid",
    bd=1
)
day_frame.grid(row=0, column=0, padx=10, sticky="n")


tk.Label(
    day_frame,
    text="Выберите день",
    font=("Arial", 13, "bold"),
    fg=PURPLE,
    bg=WHITE
).pack(pady=5)


day_var = tk.StringVar()

day_combo = ttk.Combobox(
    day_frame,
    textvariable=day_var,
    values=days,
    state="readonly",
    font=("Arial", 11),
    width=22
)
day_combo.pack(pady=10)


list_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=15,
    pady=15,
    relief="solid",
    bd=1
)
list_frame.grid(row=0, column=1, padx=10)


tk.Label(
    list_frame,
    text="Занятия",
    font=("Arial", 13, "bold"),
    fg=PURPLE,
    bg=WHITE
).grid(row=0, column=0, columnspan=2, pady=5)


lesson_listbox = tk.Listbox(
    list_frame,
    font=("Arial", 11),
    width=38,
    height=13,
    bg=WHITE,
    fg=TEXT,
    selectbackground=LIGHT_PURPLE,
    selectforeground=TEXT
)
lesson_listbox.grid(row=1, column=0)


scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=lesson_listbox.yview
)
scrollbar.grid(row=1, column=1, sticky="ns")

lesson_listbox.config(
    yscrollcommand=scrollbar.set
)


def show_schedule(event=None):
    day = day_var.get()

    lesson_listbox.delete(0, tk.END)

    if day in schedule:
        for lesson in schedule[day]:
            lesson_listbox.insert(tk.END, lesson)

    status_label.config(
        text=f"Расписание: {day}",
        fg=PURPLE
    )


day_combo.bind(
    "<<ComboboxSelected>>",
    show_schedule
)


add_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=15,
    relief="solid",
    bd=1
)
add_frame.pack(pady=20)


tk.Label(
    add_frame,
    text="Добавить занятие",
    font=("Arial", 13, "bold"),
    fg=PURPLE,
    bg=WHITE
).grid(row=0, column=0, columnspan=2, pady=5)


tk.Label(
    add_frame,
    text="Время:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=1, column=0, padx=10, pady=5)


time_entry = tk.Entry(
    add_frame,
    font=("Arial", 11),
    width=15
)
time_entry.grid(row=1, column=1, padx=10, pady=5)


tk.Label(
    add_frame,
    text="Занятие:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=2, column=0, padx=10, pady=5)


lesson_entry = tk.Entry(
    add_frame,
    font=("Arial", 11),
    width=30
)
lesson_entry.grid(row=2, column=1, padx=10, pady=5)


def add_lesson():
    day = day_var.get()
    time = time_entry.get().strip()
    lesson = lesson_entry.get().strip()

    if not day:
        status_label.config(
            text="Сначала выберите день",
            fg=RED
        )
        return

    if not time or not lesson:
        status_label.config(
            text="Заполните время и название занятия",
            fg=RED
        )
        return

    new_lesson = f"{time} — {lesson}"

    schedule[day].append(new_lesson)

    show_schedule()

    time_entry.delete(0, tk.END)
    lesson_entry.delete(0, tk.END)

    status_label.config(
        text="Занятие добавлено",
        fg=GREEN
    )


def delete_lesson():
    day = day_var.get()
    selected = lesson_listbox.curselection()

    if not day:
        status_label.config(
            text="Сначала выберите день",
            fg=RED
        )
        return

    if not selected:
        status_label.config(
            text="Выберите занятие для удаления",
            fg=RED
        )
        return

    index = selected[0]

    del schedule[day][index]

    show_schedule()

    status_label.config(
        text="Занятие удалено",
        fg=GREEN
    )


def clear_schedule():
    day = day_var.get()

    if not day:
        status_label.config(
            text="Сначала выберите день",
            fg=RED
        )
        return

    schedule[day].clear()

    show_schedule()

    status_label.config(
        text=f"Расписание дня «{day}» очищено",
        fg=GREEN
    )


button_frame = tk.Frame(
    root,
    bg=BG
)
button_frame.pack()


add_button = tk.Button(
    button_frame,
    text="Добавить",
    command=add_lesson,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=7
)
add_button.grid(row=0, column=0, padx=8)


delete_button = tk.Button(
    button_frame,
    text="Удалить",
    command=delete_lesson,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#B83F58",
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=7
)
delete_button.grid(row=0, column=1, padx=8)


clear_button = tk.Button(
    button_frame,
    text="Очистить расписание",
    command=clear_schedule,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    activebackground="#D8C5F5",
    relief="flat",
    padx=20,
    pady=7
)
clear_button.grid(row=0, column=2, padx=8)


status_label = tk.Label(
    root,
    text="Выберите день недели",
    font=("Arial", 11, "italic"),
    fg=PURPLE,
    bg=BG
)
status_label.pack(pady=15)


root.mainloop()