import tkinter as tk
from tkinter import ttk, messagebox


root = tk.Tk()
root.title("Телефонная книга")
root.geometry("950x700")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


contacts = [
    [1, "Иванов Иван Иванович", "+7 700 111 11 11", "ivanov@mail.com", "Алматы"],
    [2, "Петров Пётр Сергеевич", "+7 701 222 22 22", "petrov@mail.com", "Астана"],
    [3, "Сидорова Анна Олеговна", "+7 702 333 33 33", "sidorova@mail.com", "Шымкент"],
    [4, "Кузнецов Дмитрий Андреевич", "+7 705 444 44 44", "kuznetsov@mail.com", "Караганда"],
    [5, "Попова Елена Викторовна", "+7 707 555 55 55", "popova@mail.com", "Алматы"],
    [6, "Смирнов Алексей Николаевич", "+7 708 666 66 66", "smirnov@mail.com", "Астана"],
    [7, "Васильева Мария Игоревна", "+7 747 777 77 77", "vasilieva@mail.com", "Костанай"],
    [8, "Морозов Сергей Павлович", "+7 775 888 88 88", "morozov@mail.com", "Павлодар"],
    [9, "Новикова Ольга Дмитриевна", "+7 776 999 99 99", "novikova@mail.com", "Тараз"],
    [10, "Фёдоров Максим Романович", "+7 777 101 10 10", "fedorov@mail.com", "Актау"],
    [11, "Орлова Наталья Викторовна", "+7 700 121 21 21", "orlova@mail.com", "Атырау"],
    [12, "Волков Андрей Евгеньевич", "+7 701 232 32 32", "volkov@mail.com", "Астана"],
    [13, "Соколова Ирина Павловна", "+7 702 343 43 43", "sokolova@mail.com", "Алматы"],
    [14, "Лебедев Роман Артёмович", "+7 705 454 54 54", "lebedev@mail.com", "Павлодар"],
    [15, "Козлова Светлана Андреевна", "+7 707 565 65 65", "kozlova@mail.com", "Шымкент"],
]

sort_directions = {
    "ФИО": False,
    "Город": False,
    "ID": False
}


def refresh_table(select_id=None):
    for item in tree.get_children():
        tree.delete(item)

    for contact in contacts:
        tree.insert(
            "",
            tk.END,
            values=contact
        )

    if select_id is not None:
        for item in tree.get_children():
            values = tree.item(item, "values")
            if int(values[0]) == select_id:
                tree.selection_set(item)
                tree.focus(item)
                tree.see(item)
                break


def clear_fields():
    fio_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    city_entry.delete(0, tk.END)


def load_selected(event=None):
    selected = tree.selection()

    if not selected:
        return

    item = selected[0]
    values = tree.item(item, "values")

    fio_entry.delete(0, tk.END)
    fio_entry.insert(0, values[1])

    phone_entry.delete(0, tk.END)
    phone_entry.insert(0, values[2])

    email_entry.delete(0, tk.END)
    email_entry.insert(0, values[3])

    city_entry.delete(0, tk.END)
    city_entry.insert(0, values[4])

    info_label.config(
        text=f"Выбран контакт: {values[1]}",
        fg=TEXT
    )


def add_contact():
    fio = fio_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    city = city_entry.get().strip()

    if not fio or not phone or not email or not city:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все поля."
        )
        return

    new_id = max(contact[0] for contact in contacts) + 1

    contacts.append([
        new_id,
        fio,
        phone,
        email,
        city
    ])

    refresh_table(new_id)
    clear_fields()

    info_label.config(
        text="Новый контакт добавлен.",
        fg=GREEN
    )


def delete_contact():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите контакт."
        )
        return

    item = selected[0]
    values = tree.item(item, "values")
    contact_id = int(values[0])

    for contact in contacts:
        if contact[0] == contact_id:
            contacts.remove(contact)
            break

    refresh_table()
    clear_fields()

    info_label.config(
        text="Контакт удалён.",
        fg=GREEN
    )


def edit_contact():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Изменение",
            "Сначала выберите контакт."
        )
        return

    fio = fio_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    city = city_entry.get().strip()

    if not fio or not phone or not email or not city:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все поля."
        )
        return

    item = selected[0]
    values = tree.item(item, "values")
    contact_id = int(values[0])

    for contact in contacts:
        if contact[0] == contact_id:
            contact[1] = fio
            contact[2] = phone
            contact[3] = email
            contact[4] = city
            break

    refresh_table(contact_id)

    info_label.config(
        text="Контакт изменён.",
        fg=GREEN
    )


def show_contact():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Просмотр",
            "Сначала выберите контакт."
        )
        return

    item = selected[0]
    values = tree.item(item, "values")

    info_label.config(
        text=(
            f"ID: {values[0]}    "
            f"ФИО: {values[1]}    "
            f"Телефон: {values[2]}    "
            f"Email: {values[3]}    "
            f"Город: {values[4]}"
        ),
        fg=TEXT
    )


def sort_contacts(column):
    if column == "ФИО":
        index = 1
    elif column == "Город":
        index = 4
    else:
        index = 0

    reverse = sort_directions[column]

    if column == "ID":
        contacts.sort(
            key=lambda contact: contact[index],
            reverse=reverse
        )
    else:
        contacts.sort(
            key=lambda contact: contact[index].lower(),
            reverse=reverse
        )

    sort_directions[column] = not reverse

    refresh_table()


title = tk.Label(
    root,
    text="Телефонная книга",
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
    fill="x"
)


columns = (
    "ID",
    "ФИО",
    "Телефон",
    "Email",
    "Город"
)


tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=15
)


tree.heading(
    "ID",
    text="ID",
    command=lambda: sort_contacts("ID")
)

tree.heading(
    "ФИО",
    text="ФИО",
    command=lambda: sort_contacts("ФИО")
)

tree.heading(
    "Телефон",
    text="Телефон"
)

tree.heading(
    "Email",
    text="Email"
)

tree.heading(
    "Город",
    text="Город",
    command=lambda: sort_contacts("Город")
)


tree.column(
    "ID",
    width=50,
    anchor="center"
)

tree.column(
    "ФИО",
    width=230
)

tree.column(
    "Телефон",
    width=160
)

tree.column(
    "Email",
    width=190
)

tree.column(
    "Город",
    width=130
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
    "<<TreeviewSelect>>",
    load_selected
)


form_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=15
)
form_frame.pack(
    padx=30,
    pady=15,
    fill="x"
)


fio_label = tk.Label(
    form_frame,
    text="ФИО:",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
fio_label.grid(
    row=0,
    column=0,
    sticky="w",
    pady=5
)

fio_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=30
)
fio_entry.grid(
    row=0,
    column=1,
    padx=10,
    pady=5
)


phone_label = tk.Label(
    form_frame,
    text="Телефон:",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
phone_label.grid(
    row=1,
    column=0,
    sticky="w",
    pady=5
)

phone_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=30
)
phone_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=5
)


email_label = tk.Label(
    form_frame,
    text="Email:",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
email_label.grid(
    row=2,
    column=0,
    sticky="w",
    pady=5
)

email_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=30
)
email_entry.grid(
    row=2,
    column=1,
    padx=10,
    pady=5
)


city_label = tk.Label(
    form_frame,
    text="Город:",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
city_label.grid(
    row=3,
    column=0,
    sticky="w",
    pady=5
)

city_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=30
)
city_entry.grid(
    row=3,
    column=1,
    padx=10,
    pady=5
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=5)


add_button = tk.Button(
    buttons_frame,
    text="Добавить",
    command=add_contact,
    font=("Arial", 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=18,
    pady=8,
    relief="flat",
    cursor="hand2"
)
add_button.grid(
    row=0,
    column=0,
    padx=4
)


edit_button = tk.Button(
    buttons_frame,
    text="Изменить",
    command=edit_contact,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=18,
    pady=8,
    relief="flat",
    cursor="hand2"
)
edit_button.grid(
    row=0,
    column=1,
    padx=4
)


delete_button = tk.Button(
    buttons_frame,
    text="Удалить",
    command=delete_contact,
    font=("Arial", 10, "bold"),
    bg=RED,
    fg=WHITE,
    padx=18,
    pady=8,
    relief="flat",
    cursor="hand2"
)
delete_button.grid(
    row=0,
    column=2,
    padx=4
)


show_button = tk.Button(
    buttons_frame,
    text="Показать информацию",
    command=show_contact,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=18,
    pady=8,
    relief="flat",
    cursor="hand2"
)
show_button.grid(
    row=0,
    column=3,
    padx=4
)


clear_button = tk.Button(
    buttons_frame,
    text="Очистить поля",
    command=clear_fields,
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT,
    padx=18,
    pady=8,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(
    row=0,
    column=4,
    padx=4
)


info_label = tk.Label(
    root,
    text="Выберите контакт — его данные появятся в полях выше.",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
info_label.pack(pady=12)


refresh_table()

root.mainloop()