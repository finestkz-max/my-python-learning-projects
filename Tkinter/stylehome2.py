import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Focus Desk")
root.geometry("850x650")


BG = "#111315"
CARD = "#1B1E22"
PANEL = "#24282D"
GOLD = "#C6A66B"
IVORY = "#F3EFE6"
MUTED = "#A5A6A6"
GREEN = "#B9D6B5"
RED = "#D96A6A"
BORDER = "#353940"

root.configure(bg=BG)

style = ttk.Style(root)
style.theme_use("clam")

style.configure(
    "Title.TLabel",
    font=("Georgia", 26, "bold"),
    background=BG,
    foreground=IVORY
)

style.configure(
    "Subtitle.TLabel",
    font=("Segoe UI", 10),
    background=BG,
    foreground=MUTED
)

style.configure(
    "Section.TLabel",
    font=("Segoe UI", 12, "bold"),
    background=CARD,
    foreground=IVORY
)

style.configure(
    "Info.TLabel",
    font=("Segoe UI", 10),
    background=CARD,
    foreground=MUTED
)

style.configure(
    "My.TButton",
    font=("Segoe UI", 10, "bold"),
    background=GOLD,
    foreground=BG,
    padding=10,
    borderwidth=0
)

style.map(
    "My.TButton",
    background=[("active", "#E0C995")]
)

style.configure(
    "Secondary.TButton",
    font=("Segoe UI", 10, "bold"),
    background=PANEL,
    foreground=IVORY,
    padding=10,
    borderwidth=0
)

style.map(
    "Secondary.TButton",
    background=[("active", BORDER)]
)

style.configure(
    "Danger.TButton",
    font=("Segoe UI", 10, "bold"),
    background="#6B3034",
    foreground="#FFFFFF",
    padding=10,
    borderwidth=0
)

style.map(
    "Danger.TButton",
    background=[("active", "#8A3B40")]
)

style.configure(
    "Input.TEntry",
    font=("Segoe UI", 11),
    fieldbackground=PANEL,
    foreground=IVORY,
    insertcolor=IVORY,
    padding=9
)

style.configure(
    "Input.TCombobox",
    font=("Segoe UI", 10),
    fieldbackground=PANEL,
    background=PANEL,
    foreground=IVORY,
    arrowcolor=GOLD,
    padding=8
)

style.map(
    "Input.TCombobox",
    fieldbackground=[("readonly", PANEL)],
    foreground=[("readonly", IVORY)],
    selectbackground=[("readonly", PANEL)],
    selectforeground=[("readonly", IVORY)]
)

style.configure(
    "Treeview",
    font=("Segoe UI", 10),
    background=PANEL,
    fieldbackground=PANEL,
    foreground=IVORY,
    rowheight=35,
    borderwidth=0
)

style.map(
    "Treeview",
    background=[("selected", GOLD)],
    foreground=[("selected", BG)]
)

style.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background=CARD,
    foreground=GOLD,
    padding=10
)

tasks = [
    [1, "Изучить Python", "Высокий", "В работе"],
    [2, "Выполнить домашнее задание", "Средний", "В работе"],
    [3, "Повторить урок", "Низкий", "Выполнено"]
]

next_id = 4


def update_stats():
    total = len(tree.get_children())
    completed = 0

    for item in tree.get_children():
        values = tree.item(item, "values")

        if values[3] == "Выполнено":
            completed += 1

    in_progress = total - completed

    stats_label.config(
        text=f"Всего: {total}    "
             f"В работе: {in_progress}    "
             f"Выполнено: {completed}"
    )


def add_task(event=None):
    global next_id

    name = task_entry.get().strip()
    priority = priority_combo.get()

    if not name:
        messagebox.showwarning(
            "Новая задача",
            "Введите название задачи."
        )
        task_entry.focus_set()
        return

    item = tree.insert(
        "",
        tk.END,
        values=(next_id, name, priority, "В работе")
    )

    next_id += 1

    tree.selection_set(item)
    tree.focus(item)

    task_entry.delete(0, tk.END)

    update_stats()

    status_label.config(
        text="Задача добавлена."
    )


def change_status():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Задачи",
            "Сначала выберите задачу."
        )
        return

    for item in selected:
        values = list(tree.item(item, "values"))

        if values[3] == "Выполнено":
            values[3] = "В работе"
        else:
            values[3] = "Выполнено"

        tree.item(item, values=values)

    update_stats()

    status_label.config(
        text="Статус задачи обновлён."
    )


def delete_tasks():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Выберите задачу для удаления."
        )
        return

    for item in selected:
        tree.delete(item)

    update_stats()

    status_label.config(
        text="Выбранные задачи удалены."
    )


def clear_input():
    task_entry.delete(0, tk.END)
    task_entry.focus_set()


header = tk.Frame(
    root,
    bg=BG
)
header.pack(
    fill="x",
    padx=30,
    pady=(25, 20)
)

brand_label = tk.Label(
    header,
    text="P E R S O N A L   O R G A N I Z E R",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=GOLD
)
brand_label.pack(anchor="w")

title_label = ttk.Label(
    header,
    text="Focus Desk",
    style="Title.TLabel"
)
title_label.pack(
    anchor="w",
    pady=(7, 3)
)

subtitle_label = ttk.Label(
    header,
    text="Твои задачи. Твой темп.",
    style="Subtitle.TLabel"
)
subtitle_label.pack(anchor="w")

card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=22,
    highlightbackground=BORDER,
    highlightthickness=1
)
card.pack(
    padx=30,
    fill="both",
    expand=True
)

form_title = ttk.Label(
    card,
    text="НОВАЯ ЗАДАЧА",
    style="Section.TLabel"
)
form_title.pack(
    anchor="w",
    pady=(0, 12)
)

form_frame = tk.Frame(
    card,
    bg=CARD
)
form_frame.pack(fill="x")

task_entry = ttk.Entry(
    form_frame,
    style="Input.TEntry",
    cursor="xterm"
)
task_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10)
)

priority_combo = ttk.Combobox(
    form_frame,
    style="Input.TCombobox",
    values=("Низкий", "Средний", "Высокий"),
    state="readonly",
    width=12,
    cursor="hand2"
)
priority_combo.set("Средний")
priority_combo.pack(
    side="left",
    padx=(0, 10)
)

add_button = ttk.Button(
    form_frame,
    text="+ Добавить",
    style="My.TButton",
    command=add_task,
    cursor="hand2"
)
add_button.pack(side="left")

tasks_title = ttk.Label(
    card,
    text="МОИ ЗАДАЧИ",
    style="Section.TLabel"
)
tasks_title.pack(
    anchor="w",
    pady=(22, 10)
)

table_frame = tk.Frame(
    card,
    bg=CARD
)
table_frame.pack(
    fill="both",
    expand=True
)

columns = ("ID", "Задача", "Приоритет", "Статус")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    selectmode="extended",
    height=7,
    cursor="arrow"
)

tree.heading("ID", text="ID")
tree.heading("Задача", text="Задача")
tree.heading("Приоритет", text="Приоритет")
tree.heading("Статус", text="Статус")

tree.column("ID", width=55, anchor="center")
tree.column("Задача", width=360)
tree.column("Приоритет", width=130, anchor="center")
tree.column("Статус", width=150, anchor="center")

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)
tree.configure(yscrollcommand=scrollbar.set)

tree.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")

table_frame.rowconfigure(0, weight=1)
table_frame.columnconfigure(0, weight=1)

tree.tag_configure(
    "done",
    foreground=GREEN
)

for task in tasks:
    tag = "done" if task[3] == "Выполнено" else ""

    tree.insert(
        "",
        tk.END,
        values=task,
        tags=(tag,)
    )


actions_frame = tk.Frame(
    card,
    bg=CARD
)
actions_frame.pack(
    fill="x",
    pady=(15, 12)
)

complete_button = ttk.Button(
    actions_frame,
    text="Выполнить / вернуть",
    style="Secondary.TButton",
    command=change_status,
    cursor="hand2"
)
complete_button.pack(
    side="left",
    padx=(0, 8)
)

delete_button = ttk.Button(
    actions_frame,
    text="Удалить выбранные",
    style="Danger.TButton",
    command=delete_tasks,
    cursor="hand2"
)
delete_button.pack(
    side="left",
    padx=8
)

clear_button = ttk.Button(
    actions_frame,
    text="Очистить поле",
    style="Secondary.TButton",
    command=clear_input,
    cursor="hand2"
)
clear_button.pack(side="right")

stats_label = tk.Label(
    card,
    text="",
    font=("Segoe UI", 10, "bold"),
    bg=PANEL,
    fg=GREEN,
    padx=12,
    pady=12
)
stats_label.pack(fill="x")

status_label = ttk.Label(
    root,
    text="Готово к работе.",
    style="Subtitle.TLabel",
    cursor="arrow"
)
status_label.pack(
    anchor="w",
    padx=30,
    pady=12
)

task_entry.bind("<Return>", add_task)

update_stats()

root.mainloop()