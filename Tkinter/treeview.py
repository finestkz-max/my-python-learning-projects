import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Список сотрудников")
root.geometry("850x550")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


employees = [
    (1, "Иванов Иван Иванович", 28, "Разработчик", 450000),
    (2, "Петров Пётр Сергеевич", 32, "Тестировщик", 380000),
    (3, "Сидорова Анна Олеговна", 26, "Аналитик", 420000),
    (4, "Кузнецов Дмитрий Андреевич", 35, "Backend-разработчик", 520000),
    (5, "Попова Елена Викторовна", 29, "Frontend-разработчик", 480000),
    (6, "Смирнов Алексей Николаевич", 31, "QA Engineer", 400000),
    (7, "Васильева Мария Игоревна", 27, "HR-менеджер", 350000),
    (8, "Морозов Сергей Павлович", 40, "Системный администратор", 460000),
    (9, "Новикова Ольга Дмитриевна", 33, "Project Manager", 550000),
    (10, "Фёдоров Максим Романович", 30, "DevOps Engineer", 600000),
]


def load_employees():
    for employee in employees:
        tree.insert(
            "",
            tk.END,
            values=employee
        )


def delete_selected():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите сотрудника."
        )
        return

    for item in selected:
        tree.delete(item)

    info_label.config(
        text="Сотрудник удалён",
        fg=GREEN
    )


def add_employee():
    new_employee = (
        11,
        "Александров Алексей Викторович",
        25,
        "Python-разработчик",
        430000
    )

    tree.insert(
        "",
        tk.END,
        values=new_employee
    )

    info_label.config(
        text="Новый сотрудник добавлен",
        fg=GREEN
    )


def show_employee(event=None):
    selected = tree.selection()

    if not selected:
        return

    item = selected[0]
    values = tree.item(item, "values")

    info_label.config(
        text=(
            f"ID: {values[0]}    "
            f"ФИО: {values[1]}    "
            f"Возраст: {values[2]}    "
            f"Должность: {values[3]}    "
            f"Зарплата: {values[4]} тг"
        ),
        fg=TEXT
    )


title = tk.Label(
    root,
    text="Список сотрудников",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)


table_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=10,
    pady=10
)
table_frame.pack(
    padx=30,
    fill="both"
)


columns = (
    "ID",
    "ФИО",
    "Возраст",
    "Должность",
    "Зарплата"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=18
)

tree.heading(
    "ID",
    text="ID"
)

tree.heading(
    "ФИО",
    text="ФИО"
)

tree.heading(
    "Возраст",
    text="Возраст"
)

tree.heading(
    "Должность",
    text="Должность"
)

tree.heading(
    "Зарплата",
    text="Зарплата"
)


tree.column(
    "ID",
    width=50,
    anchor="center"
)

tree.column(
    "ФИО",
    width=230,
    anchor="w"
)

tree.column(
    "Возраст",
    width=80,
    anchor="center"
)

tree.column(
    "Должность",
    width=230,
    anchor="w"
)

tree.column(
    "Зарплата",
    width=130,
    anchor="center"
)


scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scrollbar.set
)

tree.grid(
    row=0,
    column=0
)

scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


tree.bind(
    "<Double-1>",
    show_employee
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=20)


delete_button = tk.Button(
    buttons_frame,
    text="Удалить выбранного",
    command=delete_selected,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
delete_button.grid(
    row=0,
    column=0,
    padx=5
)


add_button = tk.Button(
    buttons_frame,
    text="Добавить",
    command=add_employee,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
add_button.grid(
    row=0,
    column=1,
    padx=5
)


info_label = tk.Label(
    root,
    text="Дважды кликните по сотруднику, чтобы увидеть информацию",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
info_label.pack(
    padx=30,
    pady=5
)


load_employees()

root.mainloop()