import tkinter as tk
from tkinter import ttk, messagebox, simpledialog


root = tk.Tk()
root.title("Структура компании")
root.geometry("1100x700")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


employees = {
    "backend": [
        [1, "Иван Петров", "Python", 28, 500000],
        [2, "Алексей Сидоров", "Python", 31, 520000],
    ],
    "frontend": [
        [3, "Анна Кузнецова", "Frontend", 26, 450000],
        [4, "Дмитрий Смирнов", "Frontend", 29, 470000],
    ],
    "accounting": [
        [5, "Елена Иванова", "Бухгалтер", 35, 400000],
        [6, "Ольга Петрова", "Главный бухгалтер", 42, 550000],
    ],
    "hr": [
        [7, "Мария Волкова", "HR-менеджер", 30, 380000],
        [8, "Наталья Орлова", "Рекрутер", 27, 350000],
    ],
    "sales": [
        [9, "Сергей Морозов", "Менеджер", 33, 420000],
        [10, "Роман Фёдоров", "Менеджер", 29, 390000],
    ],
}

sort_directions = {
    "ФИО": False,
    "Зарплата": False
}

next_employee_id = 11


def get_department_key(item):
    return tree.item(item, "values")[0]


def refresh_employees():
    for item in employee_tree.get_children():
        employee_tree.delete(item)

    selected_department = tree.selection()

    if not selected_department:
        department_label.config(text="Отдел не выбран")
        employee_count_label.config(text="Количество сотрудников: 0")
        clear_employee_fields()
        return

    department_item = selected_department[0]
    department_key = get_department_key(department_item)
    department_name = tree.item(
        department_item,
        "text"
    )

    department_label.config(
        text=f"Сотрудники: {department_name}"
    )

    department_employees = employees.get(
        department_key,
        []
    )

    for employee in department_employees:
        employee_tree.insert(
            "",
            tk.END,
            values=employee
        )

    employee_count_label.config(
        text=f"Количество сотрудников: {len(department_employees)}"
    )

    clear_employee_fields()


def on_department_select(event=None):
    refresh_employees()


def add_department():
    selected = tree.selection()

    if selected:
        parent = selected[0]
    else:
        parent = company

    name = simpledialog.askstring(
        "Добавление подразделения",
        "Введите название подразделения:"
    )

    if not name:
        return

    new_key = f"department_{len(employees) + len(tree.get_children()) + 1}"

    new_item = tree.insert(
        parent,
        "end",
        text=name,
        values=(new_key,),
        open=True
    )

    employees[new_key] = []

    tree.selection_set(new_item)
    tree.focus(new_item)

    refresh_employees()


def collect_descendants(item):
    result = []

    for child in tree.get_children(item):
        result.append(child)
        result.extend(
            collect_descendants(child)
        )

    return result


def delete_department():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите подразделение."
        )
        return

    item = selected[0]

    if item == company:
        messagebox.showwarning(
            "Удаление",
            "Компания является корневым элементом и не удаляется."
        )
        return

    answer = messagebox.askyesno(
        "Удаление",
        "Удалить подразделение вместе с дочерними отделами?"
    )

    if not answer:
        return

    items_to_delete = [item]
    items_to_delete.extend(
        collect_descendants(item)
    )

    for current_item in items_to_delete:
        key = get_department_key(current_item)
        employees.pop(key, None)

    tree.delete(item)

    refresh_employees()


def add_employee():
    global next_employee_id

    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Ошибка",
            "Сначала выберите подразделение."
        )
        return

    fio = fio_entry.get().strip()
    position = position_entry.get().strip()
    age_text = age_entry.get().strip()
    salary_text = salary_entry.get().strip()

    if not fio or not position or not age_text or not salary_text:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все поля."
        )
        return

    if not age_text.isdigit() or not salary_text.isdigit():
        messagebox.showwarning(
            "Ошибка",
            "Возраст и зарплата должны быть числами."
        )
        return

    age = int(age_text)
    salary = int(salary_text)

    if age <= 0 or salary <= 0:
        messagebox.showwarning(
            "Ошибка",
            "Возраст и зарплата должны быть больше 0."
        )
        return

    department_key = get_department_key(
        selected[0]
    )

    if department_key not in employees:
        employees[department_key] = []

    employees[department_key].append(
        [
            next_employee_id,
            fio,
            position,
            age,
            salary
        ]
    )

    next_employee_id += 1

    refresh_employees()
    clear_employee_fields()

    info_label.config(
        text="Сотрудник добавлен.",
        fg=GREEN
    )


def delete_employee():
    selected_department = tree.selection()
    selected_employee = employee_tree.selection()

    if not selected_department:
        messagebox.showwarning(
            "Ошибка",
            "Сначала выберите подразделение."
        )
        return

    if not selected_employee:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите сотрудника."
        )
        return

    department_key = get_department_key(
        selected_department[0]
    )

    employee_item = selected_employee[0]
    values = employee_tree.item(
        employee_item,
        "values"
    )

    employee_id = int(values[0])

    employees[department_key] = [
        employee
        for employee in employees[department_key]
        if employee[0] != employee_id
    ]

    refresh_employees()

    info_label.config(
        text="Сотрудник удалён.",
        fg=GREEN
    )


def load_employee():
    selected = employee_tree.selection()

    if not selected:
        return

    item = selected[0]
    values = employee_tree.item(
        item,
        "values"
    )

    fio_entry.delete(0, tk.END)
    fio_entry.insert(0, values[1])

    position_entry.delete(0, tk.END)
    position_entry.insert(0, values[2])

    age_entry.delete(0, tk.END)
    age_entry.insert(0, values[3])

    salary_entry.delete(0, tk.END)
    salary_entry.insert(0, values[4])

    info_label.config(
        text=(
            f"ID: {values[0]} | "
            f"ФИО: {values[1]} | "
            f"Должность: {values[2]} | "
            f"Возраст: {values[3]} | "
            f"Зарплата: {values[4]} тг"
        ),
        fg=TEXT
    )


def edit_employee():
    selected_department = tree.selection()
    selected_employee = employee_tree.selection()

    if not selected_department:
        messagebox.showwarning(
            "Ошибка",
            "Сначала выберите подразделение."
        )
        return

    if not selected_employee:
        messagebox.showwarning(
            "Изменение",
            "Сначала выберите сотрудника."
        )
        return

    fio = fio_entry.get().strip()
    position = position_entry.get().strip()
    age_text = age_entry.get().strip()
    salary_text = salary_entry.get().strip()

    if not fio or not position or not age_text or not salary_text:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все поля."
        )
        return

    if not age_text.isdigit() or not salary_text.isdigit():
        messagebox.showwarning(
            "Ошибка",
            "Возраст и зарплата должны быть числами."
        )
        return

    age = int(age_text)
    salary = int(salary_text)

    department_key = get_department_key(
        selected_department[0]
    )

    employee_item = selected_employee[0]
    values = employee_tree.item(
        employee_item,
        "values"
    )

    employee_id = int(values[0])

    for employee in employees[department_key]:
        if employee[0] == employee_id:
            employee[1] = fio
            employee[2] = position
            employee[3] = age
            employee[4] = salary
            break

    refresh_employees()

    info_label.config(
        text="Данные сотрудника изменены.",
        fg=GREEN
    )


def clear_employee_fields():
    fio_entry.delete(0, tk.END)
    position_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    salary_entry.delete(0, tk.END)


def sort_employees(column):
    selected_department = tree.selection()

    if not selected_department:
        return

    department_key = get_department_key(
        selected_department[0]
    )

    if column == "ФИО":
        index = 1
    else:
        index = 4

    reverse = sort_directions[column]

    employees[department_key].sort(
        key=lambda employee: employee[index]
        if column == "Зарплата"
        else employee[index].lower(),
        reverse=reverse
    )

    sort_directions[column] = not reverse

    refresh_employees()


title = tk.Label(
    root,
    text="Структура компании",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=15)


main_frame = tk.Frame(
    root,
    bg=BG
)
main_frame.pack(
    padx=25,
    pady=5,
    fill="both"
)


left_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=10,
    pady=10
)
left_frame.grid(
    row=0,
    column=0,
    sticky="n"
)


right_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=10,
    pady=10
)
right_frame.grid(
    row=0,
    column=1,
    padx=15,
    sticky="n"
)


left_title = tk.Label(
    left_frame,
    text="Структура компании",
    font=("Arial", 15, "bold"),
    bg=WHITE,
    fg=PURPLE
)
left_title.pack(pady=5)


tree_container = tk.Frame(
    left_frame,
    bg=WHITE
)
tree_container.pack()


tree = ttk.Treeview(
    tree_container,
    height=23
)
tree.pack(
    side="left"
)


tree_scrollbar = ttk.Scrollbar(
    tree_container,
    orient="vertical",
    command=tree.yview
)
tree_scrollbar.pack(
    side="right",
    fill="y"
)


tree.configure(
    yscrollcommand=tree_scrollbar.set
)


company = tree.insert(
    "",
    "end",
    text="Компания",
    values=("company",),
    open=True
)


it_department = tree.insert(
    company,
    "end",
    text="IT",
    values=("it",),
    open=True
)


backend = tree.insert(
    it_department,
    "end",
    text="Backend",
    values=("backend",),
    open=True
)


frontend = tree.insert(
    it_department,
    "end",
    text="Frontend",
    values=("frontend",),
    open=True
)


accounting = tree.insert(
    company,
    "end",
    text="Бухгалтерия",
    values=("accounting",)
)


hr = tree.insert(
    company,
    "end",
    text="HR",
    values=("hr",)
)


sales = tree.insert(
    company,
    "end",
    text="Отдел продаж",
    values=("sales",)
)


tree.bind(
    "<<TreeviewSelect>>",
    on_department_select
)


department_buttons = tk.Frame(
    left_frame,
    bg=WHITE
)
department_buttons.pack(pady=10)


add_department_button = tk.Button(
    department_buttons,
    text="Добавить подраздел",
    command=add_department,
    font=("Arial", 9, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=10,
    pady=7,
    relief="flat"
)
add_department_button.grid(
    row=0,
    column=0,
    padx=3
)


delete_department_button = tk.Button(
    department_buttons,
    text="Удалить подраздел",
    command=delete_department,
    font=("Arial", 9, "bold"),
    bg=RED,
    fg=WHITE,
    padx=10,
    pady=7,
    relief="flat"
)
delete_department_button.grid(
    row=0,
    column=1,
    padx=3
)


right_title = tk.Label(
    right_frame,
    text="Сотрудники отдела",
    font=("Arial", 15, "bold"),
    bg=WHITE,
    fg=PURPLE
)
right_title.pack(pady=5)


department_label = tk.Label(
    right_frame,
    text="Отдел не выбран",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
department_label.pack(pady=5)


employee_table_frame = tk.Frame(
    right_frame,
    bg=WHITE
)
employee_table_frame.pack()


employee_columns = (
    "ID",
    "ФИО",
    "Должность",
    "Возраст",
    "Зарплата"
)


employee_tree = ttk.Treeview(
    employee_table_frame,
    columns=employee_columns,
    show="headings",
    height=12
)


employee_tree.heading(
    "ID",
    text="ID"
)

employee_tree.heading(
    "ФИО",
    text="ФИО",
    command=lambda: sort_employees("ФИО")
)

employee_tree.heading(
    "Должность",
    text="Должность"
)

employee_tree.heading(
    "Возраст",
    text="Возраст"
)

employee_tree.heading(
    "Зарплата",
    text="Зарплата",
    command=lambda: sort_employees("Зарплата")
)


employee_tree.column(
    "ID",
    width=45,
    anchor="center"
)

employee_tree.column(
    "ФИО",
    width=170
)

employee_tree.column(
    "Должность",
    width=120
)

employee_tree.column(
    "Возраст",
    width=70,
    anchor="center"
)

employee_tree.column(
    "Зарплата",
    width=110,
    anchor="center"
)


employee_scrollbar = ttk.Scrollbar(
    employee_table_frame,
    orient="vertical",
    command=employee_tree.yview
)


employee_tree.configure(
    yscrollcommand=employee_scrollbar.set
)


employee_tree.grid(
    row=0,
    column=0
)

employee_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


employee_tree.bind(
    "<<TreeviewSelect>>",
    lambda event: load_employee()
)


form_frame = tk.Frame(
    right_frame,
    bg=WHITE
)
form_frame.pack(
    pady=10
)


tk.Label(
    form_frame,
    text="ФИО:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
).grid(
    row=0,
    column=0,
    sticky="w",
    pady=4
)


fio_entry = tk.Entry(
    form_frame,
    width=30,
    font=("Arial", 10)
)
fio_entry.grid(
    row=0,
    column=1,
    padx=8,
    pady=4
)


tk.Label(
    form_frame,
    text="Должность:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
).grid(
    row=1,
    column=0,
    sticky="w",
    pady=4
)


position_entry = tk.Entry(
    form_frame,
    width=30,
    font=("Arial", 10)
)
position_entry.grid(
    row=1,
    column=1,
    padx=8,
    pady=4
)


tk.Label(
    form_frame,
    text="Возраст:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
).grid(
    row=2,
    column=0,
    sticky="w",
    pady=4
)


age_entry = tk.Entry(
    form_frame,
    width=30,
    font=("Arial", 10)
)
age_entry.grid(
    row=2,
    column=1,
    padx=8,
    pady=4
)


tk.Label(
    form_frame,
    text="Зарплата:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
).grid(
    row=3,
    column=0,
    sticky="w",
    pady=4
)


salary_entry = tk.Entry(
    form_frame,
    width=30,
    font=("Arial", 10)
)
salary_entry.grid(
    row=3,
    column=1,
    padx=8,
    pady=4
)


employee_buttons = tk.Frame(
    right_frame,
    bg=WHITE
)
employee_buttons.pack(pady=5)


add_employee_button = tk.Button(
    employee_buttons,
    text="Добавить сотрудника",
    command=add_employee,
    font=("Arial", 9, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=10,
    pady=7,
    relief="flat"
)
add_employee_button.grid(
    row=0,
    column=0,
    padx=3
)


edit_employee_button = tk.Button(
    employee_buttons,
    text="Изменить",
    command=edit_employee,
    font=("Arial", 9, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=10,
    pady=7,
    relief="flat"
)
edit_employee_button.grid(
    row=0,
    column=1,
    padx=3
)


delete_employee_button = tk.Button(
    employee_buttons,
    text="Удалить сотрудника",
    command=delete_employee,
    font=("Arial", 9, "bold"),
    bg=RED,
    fg=WHITE,
    padx=10,
    pady=7,
    relief="flat"
)
delete_employee_button.grid(
    row=0,
    column=2,
    padx=3
)


employee_count_label = tk.Label(
    right_frame,
    text="Количество сотрудников: 0",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=PURPLE
)
employee_count_label.pack(pady=8)


info_label = tk.Label(
    root,
    text="Выберите подразделение слева",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
info_label.pack(pady=10)


refresh_employees()

root.mainloop()