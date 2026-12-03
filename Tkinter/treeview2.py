import tkinter as tk
from tkinter import ttk, simpledialog, messagebox


root = tk.Tk()
root.title("Файловая структура")
root.geometry("800x650")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


def show_selected(event=None):
    selected = tree.selection()

    if selected:
        item = selected[0]
        name = tree.item(item, "text")

        info_label.config(
            text=f"Выбрано: {name}"
        )


def delete_selected():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите элемент."
        )
        return

    item = selected[0]

    if item == company:
        messagebox.showwarning(
            "Удаление",
            "Корневой элемент удалить нельзя."
        )
        return

    tree.delete(item)

    info_label.config(
        text="Элемент удалён",
        fg=GREEN
    )


def add_department():
    selected = tree.selection()

    if selected:
        parent = selected[0]
    else:
        parent = ""

    name = simpledialog.askstring(
        "Добавить подраздел",
        "Введите название нового подраздела:"
    )

    if not name:
        return

    tree.insert(
        parent,
        "end",
        text=name
    )

    info_label.config(
        text=f"Добавлен элемент: {name}",
        fg=GREEN
    )


title = tk.Label(
    root,
    text="Файловая структура организации",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)


tree_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
tree_frame.pack(
    padx=30,
    fill="both"
)


tree = ttk.Treeview(
    tree_frame,
    height=23
)

scrollbar = ttk.Scrollbar(
    tree_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scrollbar.set
)

tree.grid(
    row=0,
    column=0,
    sticky="nsew"
)

scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


company = tree.insert(
    "",
    "end",
    text="Компания",
    open=True
)


development = tree.insert(
    company,
    "end",
    text="Отдел разработки",
    open=True
)


backend = tree.insert(
    development,
    "end",
    text="Backend",
    open=True
)

tree.insert(
    backend,
    "end",
    text="Иван"
)

tree.insert(
    backend,
    "end",
    text="Алексей"
)

tree.insert(
    development,
    "end",
    text="Frontend",
    open=True
)

tree.insert(
    development.get if False else development,
    "end",
    text="Анна"
)


tree.insert(
    development,
    "end",
    text="Дмитрий"
)


testing = tree.insert(
    company,
    "end",
    text="Отдел тестирования",
    open=True
)


qa = tree.insert(
    testing,
    "end",
    text="QA",
    open=True
)

tree.insert(
    qa,
    "end",
    text="Мария"
)

tree.insert(
    qa,
    "end",
    text="Сергей"
)

automation = tree.insert(
    testing,
    "end",
    text="Automation",
    open=True
)

tree.insert(
    automation,
    "end",
    text="Ольга"
)

tree.insert(
    automation,
    "end",
    text="Дмитрий"
)


it_department = tree.insert(
    company,
    "end",
    text="IT-отдел",
    open=True
)


sys_admin = tree.insert(
    it_department,
    "end",
    text="Системные администраторы",
    open=True
)

tree.insert(
    sys_admin,
    "end",
    text="Александр"
)

tree.insert(
    sys_admin,
    "end",
    text="Николай"
)

network_admin = tree.insert(
    it_department,
    "end",
    text="Сетевые администраторы",
    open=True
)

tree.insert(
    network_admin,
    "end",
    text="Виктор"
)

tree.insert(
    network_admin,
    "end",
    text="Роман"
)


hr_department = tree.insert(
    company,
    "end",
    text="HR-отдел",
    open=True
)

tree.insert(
    hr_department,
    "end",
    text="Рекрутинг",
    open=True
)

recruiting = tree.get_children(hr_department)[0]

tree.insert(
    recruiting,
    "end",
    text="Елена"
)

tree.insert(
    recruiting,
    "end",
    text="Татьяна"
)

tree.insert(
    hr_department,
    "end",
    text="Обучение",
    open=True
)

training = tree.get_children(hr_department)[1]

tree.insert(
    training,
    "end",
    text="Ирина"
)

tree.insert(
    training,
    "end",
    text="Алина"
)


tree.bind(
    "<<TreeviewSelect>>",
    show_selected
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=20)


delete_button = tk.Button(
    buttons_frame,
    text="Удалить",
    command=delete_selected,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    padx=25,
    pady=9,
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
    text="Добавить подраздел",
    command=add_department,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=25,
    pady=9,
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
    text="Выберите элемент",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
)
info_label.pack(pady=5)


root.mainloop()