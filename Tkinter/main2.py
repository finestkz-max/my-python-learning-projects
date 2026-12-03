import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.title("Система управления студентами")
root.geometry("850x600")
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
    text="🎓 Управление студентами",
    font=("Arial", 22, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.pack(pady=20)


students = []


main_frame = tk.Frame(
    root,
    bg=BG
)
main_frame.pack(padx=25)


list_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=15,
    pady=15,
    relief="solid",
    bd=1
)
list_frame.grid(row=0, column=0, padx=15, sticky="n")


tk.Label(
    list_frame,
    text="Список студентов",
    font=("Arial", 14, "bold"),
    fg=PURPLE,
    bg=WHITE
).grid(row=0, column=0, columnspan=2, pady=10)


student_listbox = tk.Listbox(
    list_frame,
    font=("Arial", 11),
    width=35,
    height=18,
    bg=WHITE,
    fg=TEXT,
    selectbackground=LIGHT_PURPLE,
    selectforeground=TEXT
)
student_listbox.grid(row=1, column=0)


scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=student_listbox.yview
)
scrollbar.grid(row=1, column=1, sticky="ns")

student_listbox.config(
    yscrollcommand=scrollbar.set
)


form_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=25,
    pady=20,
    relief="solid",
    bd=1
)
form_frame.grid(row=0, column=1, padx=15, sticky="n")


tk.Label(
    form_frame,
    text="Данные студента",
    font=("Arial", 14, "bold"),
    fg=PURPLE,
    bg=WHITE
).grid(row=0, column=0, columnspan=2, pady=10)


tk.Label(
    form_frame,
    text="ФИО:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=1, column=0, padx=10, pady=10, sticky="w")


fio_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=30
)
fio_entry.grid(row=1, column=1, padx=10, pady=10)


tk.Label(
    form_frame,
    text="Группа:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=2, column=0, padx=10, pady=10, sticky="w")


group_var = tk.StringVar()

group_combo = ttk.Combobox(
    form_frame,
    textvariable=group_var,
    values=[
        "IT-101",
        "IT-102",
        "IT-103",
        "PY-101",
        "PY-102"
    ],
    state="readonly",
    width=27,
    font=("Arial", 11)
)
group_combo.grid(row=2, column=1, padx=10, pady=10)


tk.Label(
    form_frame,
    text="Специальность:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=3, column=0, padx=10, pady=10, sticky="w")


specialty_var = tk.StringVar()

specialty_combo = ttk.Combobox(
    form_frame,
    textvariable=specialty_var,
    values=[
        "Python-разработка",
        "Web-разработка",
        "Data Science",
        "Кибербезопасность"
    ],
    state="readonly",
    width=27,
    font=("Arial", 11)
)
specialty_combo.grid(row=3, column=1, padx=10, pady=10)


def update_list():
    student_listbox.delete(0, tk.END)

    for student in students:
        student_listbox.insert(
            tk.END,
            student["fio"]
        )


def clear_form():
    fio_entry.delete(0, tk.END)
    group_var.set("")
    specialty_var.set("")


def select_student(event=None):
    selected = student_listbox.curselection()

    if not selected:
        return

    index = selected[0]
    student = students[index]

    fio_entry.delete(0, tk.END)
    fio_entry.insert(0, student["fio"])

    group_var.set(student["group"])
    specialty_var.set(student["specialty"])


student_listbox.bind(
    "<<ListboxSelect>>",
    select_student
)


def add_student():
    fio = fio_entry.get().strip()
    group = group_var.get()
    specialty = specialty_var.get()

    if not fio:
        status_label.config(
            text="Ошибка: введите ФИО",
            fg=RED
        )
        return

    for student in students:
        if student["fio"].lower() == fio.lower():
            status_label.config(
                text="Ошибка: такой студент уже существует",
                fg=RED
            )
            return

    student = {
        "fio": fio,
        "group": group,
        "specialty": specialty
    }

    students.append(student)

    update_list()
    clear_form()

    status_label.config(
        text="Студент успешно добавлен",
        fg=GREEN
    )


def edit_student():
    selected = student_listbox.curselection()

    if not selected:
        status_label.config(
            text="Выберите студента для изменения",
            fg=RED
        )
        return

    fio = fio_entry.get().strip()
    group = group_var.get()
    specialty = specialty_var.get()

    if not fio:
        status_label.config(
            text="Ошибка: введите ФИО",
            fg=RED
        )
        return

    index = selected[0]

    for i, student in enumerate(students):
        if i != index and student["fio"].lower() == fio.lower():
            status_label.config(
                text="Ошибка: такой студент уже существует",
                fg=RED
            )
            return

    students[index]["fio"] = fio
    students[index]["group"] = group
    students[index]["specialty"] = specialty

    update_list()

    student_listbox.selection_set(index)
    student_listbox.activate(index)

    status_label.config(
        text="Данные студента изменены",
        fg=GREEN
    )


def delete_student():
    selected = student_listbox.curselection()

    if not selected:
        status_label.config(
            text="Выберите студента для удаления",
            fg=RED
        )
        return

    index = selected[0]

    del students[index]

    update_list()
    clear_form()

    status_label.config(
        text="Студент удалён",
        fg=GREEN
    )


button_frame = tk.Frame(
    form_frame,
    bg=WHITE
)
button_frame.grid(row=4, column=0, columnspan=2, pady=20)


add_button = tk.Button(
    button_frame,
    text="Добавить",
    command=add_student,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=12,
    pady=7
)
add_button.grid(row=0, column=0, padx=5)


edit_button = tk.Button(
    button_frame,
    text="Изменить",
    command=edit_student,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    activebackground="#D8C5F5",
    relief="flat",
    padx=12,
    pady=7
)
edit_button.grid(row=0, column=1, padx=5)


delete_button = tk.Button(
    button_frame,
    text="Удалить",
    command=delete_student,
    font=("Arial", 10, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#B83F58",
    activeforeground=WHITE,
    relief="flat",
    padx=12,
    pady=7
)
delete_button.grid(row=0, column=2, padx=5)


status_label = tk.Label(
    root,
    text="Выберите студента или добавьте нового",
    font=("Arial", 11, "italic"),
    fg=PURPLE,
    bg=BG
)
status_label.pack(pady=15)


root.mainloop()