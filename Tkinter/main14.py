import tkinter as tk


root = tk.Tk()
root.title("Менеджер контактов")
root.geometry("750x600")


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
    text="📱 Мои контакты",
    font=("Arial", 22, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.pack(pady=20)


main_frame = tk.Frame(
    root,
    bg=BG
)
main_frame.pack()


form_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=20,
    pady=15,
    relief="solid",
    bd=1
)
form_frame.grid(row=0, column=0, padx=15, sticky="n")


tk.Label(
    form_frame,
    text="Добавить контакт",
    font=("Arial", 14, "bold"),
    fg=PURPLE,
    bg=WHITE
).grid(row=0, column=0, columnspan=2, pady=10)


tk.Label(
    form_frame,
    text="Имя:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=1, column=0, padx=5, pady=8, sticky="w")

name_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=25
)
name_entry.grid(row=1, column=1, padx=5, pady=8)


tk.Label(
    form_frame,
    text="Телефон:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=2, column=0, padx=5, pady=8, sticky="w")

phone_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=25
)
phone_entry.grid(row=2, column=1, padx=5, pady=8)


tk.Label(
    form_frame,
    text="Город:",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE
).grid(row=3, column=0, padx=5, pady=8, sticky="w")

city_entry = tk.Entry(
    form_frame,
    font=("Arial", 11),
    width=25
)
city_entry.grid(row=3, column=1, padx=5, pady=8)


def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    city = city_entry.get().strip()

    if not name or not phone or not city:
        status_label.config(
            text="Заполните все поля",
            fg=RED
        )
        return

    contact = f"{name} | {phone} | {city}"

    contacts.append(contact)
    refresh_list()

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    city_entry.delete(0, tk.END)

    status_label.config(
        text="Контакт добавлен",
        fg=GREEN
    )


add_button = tk.Button(
    form_frame,
    text="Добавить",
    command=add_contact,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=7
)
add_button.grid(row=4, column=0, columnspan=2, pady=15)


list_frame = tk.Frame(
    main_frame,
    bg=BG
)
list_frame.grid(row=0, column=1, padx=15, sticky="n")


tk.Label(
    list_frame,
    text="Контакты",
    font=("Arial", 14, "bold"),
    fg=PURPLE,
    bg=BG
).pack(pady=5)


search_frame = tk.Frame(
    list_frame,
    bg=BG
)
search_frame.pack(pady=5)


search_entry = tk.Entry(
    search_frame,
    font=("Arial", 11),
    width=25
)
search_entry.grid(row=0, column=0, padx=5)


contact_listbox = tk.Listbox(
    list_frame,
    font=("Arial", 11),
    width=42,
    height=12,
    bg=WHITE,
    fg=TEXT,
    selectbackground=LIGHT_PURPLE,
    selectforeground=TEXT
)
contact_listbox.pack(side="left")


scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=contact_listbox.yview
)
scrollbar.pack(side="right", fill="y")

contact_listbox.config(
    yscrollcommand=scrollbar.set
)


contacts = []


def refresh_list(items=None):
    contact_listbox.delete(0, tk.END)

    if items is None:
        items = contacts

    for contact in items:
        contact_listbox.insert(tk.END, contact)


def search_contact():
    search_text = search_entry.get().strip().lower()

    if not search_text:
        refresh_list()
        return

    filtered = [
        contact for contact in contacts
        if contact.split(" | ")[0].lower().startswith(search_text)
    ]

    refresh_list(filtered)


search_button = tk.Button(
    search_frame,
    text="Поиск",
    command=search_contact,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    relief="flat",
    padx=10,
    pady=3
)
search_button.grid(row=0, column=1)


def show_contact(event=None):
    selected = contact_listbox.curselection()

    if not selected:
        return

    contact = contact_listbox.get(selected[0])
    parts = contact.split(" | ")

    if len(parts) == 3:
        name_label.config(text=f"Имя: {parts[0]}")
        phone_label.config(text=f"Телефон: {parts[1]}")
        city_label.config(text=f"Город: {parts[2]}")


contact_listbox.bind(
    "<<ListboxSelect>>",
    show_contact
)


details_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=10,
    relief="solid",
    bd=1
)
details_frame.pack(pady=20)


name_label = tk.Label(
    details_frame,
    text="Имя: —",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE,
    width=45,
    anchor="w"
)
name_label.pack(pady=3)


phone_label = tk.Label(
    details_frame,
    text="Телефон: —",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE,
    width=45,
    anchor="w"
)
phone_label.pack(pady=3)


city_label = tk.Label(
    details_frame,
    text="Город: —",
    font=("Arial", 11),
    fg=TEXT,
    bg=WHITE,
    width=45,
    anchor="w"
)
city_label.pack(pady=3)


button_frame = tk.Frame(
    root,
    bg=BG
)
button_frame.pack()


def delete_contact():
    selected = contact_listbox.curselection()

    if not selected:
        status_label.config(
            text="Выберите контакт для удаления",
            fg=RED
        )
        return

    contact = contact_listbox.get(selected[0])

    if contact in contacts:
        contacts.remove(contact)

    refresh_list()

    name_label.config(text="Имя: —")
    phone_label.config(text="Телефон: —")
    city_label.config(text="Город: —")

    status_label.config(
        text="Контакт удалён",
        fg=GREEN
    )


def clear_contacts():
    contacts.clear()
    contact_listbox.delete(0, tk.END)

    name_label.config(text="Имя: —")
    phone_label.config(text="Телефон: —")
    city_label.config(text="Город: —")

    status_label.config(
        text="Все контакты удалены",
        fg=GREEN
    )


delete_button = tk.Button(
    button_frame,
    text="Удалить",
    command=delete_contact,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#B83F58",
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=7
)
delete_button.grid(row=0, column=0, padx=10)


clear_button = tk.Button(
    button_frame,
    text="Очистить",
    command=clear_contacts,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    activebackground="#D8C5F5",
    relief="flat",
    padx=20,
    pady=7
)
clear_button.grid(row=0, column=1, padx=10)


status_label = tk.Label(
    root,
    text="Добавьте первый контакт",
    font=("Arial", 11, "italic"),
    fg=PURPLE,
    bg=BG
)
status_label.pack(pady=10)


root.mainloop()