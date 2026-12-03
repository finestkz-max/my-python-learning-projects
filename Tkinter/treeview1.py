import tkinter as tk
from tkinter import ttk, messagebox


root = tk.Tk()
root.title("Каталог товаров")
root.geometry("850x650")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


products = [
    [1, "Ноутбук", "Электроника", 450000, 5],
    [2, "Мышь", "Периферия", 12000, 20],
    [3, "Клавиатура", "Периферия", 25000, 15],
    [4, "Монитор", "Электроника", 180000, 8],
    [5, "Наушники", "Аудио", 35000, 12],
    [6, "Принтер", "Оргтехника", 95000, 6],
    [7, "Веб-камера", "Аксессуары", 28000, 10],
    [8, "Микрофон", "Аудио", 42000, 7],
    [9, "Флешка", "Носители", 8000, 30],
    [10, "SSD", "Комплектующие", 55000, 14],
]

sort_directions = {
    "Название": False,
    "Цена": False,
    "Количество": False
}


def update_table():
    for item in tree.get_children():
        tree.delete(item)

    for product in products:
        tree.insert(
            "",
            tk.END,
            values=product
        )

    update_total()


def add_product():
    new_product = [
        len(products) + 1,
        "Планшет",
        "Электроника",
        150000,
        9
    ]

    products.append(new_product)
    update_table()


def delete_product():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите товар."
        )
        return

    item = selected[0]
    values = tree.item(item, "values")
    product_id = int(values[0])

    for product in products:
        if product[0] == product_id:
            products.remove(product)
            break

    update_table()


def change_price():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Изменение цены",
            "Сначала выберите товар."
        )
        return

    new_price_text = price_entry.get().strip()

    if not new_price_text.isdigit():
        messagebox.showwarning(
            "Ошибка",
            "Введите новую цену числом."
        )
        return

    new_price = int(new_price_text)

    if new_price <= 0:
        messagebox.showwarning(
            "Ошибка",
            "Цена должна быть больше 0."
        )
        return

    item = selected[0]
    values = tree.item(item, "values")
    product_id = int(values[0])

    for product in products:
        if product[0] == product_id:
            product[3] = new_price
            break

    price_entry.delete(0, tk.END)
    update_table()


def sort_products(column):
    index = {
        "Название": 1,
        "Цена": 3,
        "Количество": 4
    }[column]

    reverse = sort_directions[column]

    products.sort(
        key=lambda product: product[index],
        reverse=reverse
    )

    sort_directions[column] = not reverse

    update_table()


def update_total():
    count = len(products)

    total = sum(
        product[3] * product[4]
        for product in products
    )

    total_label.config(
        text=f"Выбрано товаров: {count}    "
             f"Общая стоимость: {total:,} тг".replace(",", " ")
    )


title = tk.Label(
    root,
    text="Каталог товаров",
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
    "Название",
    "Категория",
    "Цена",
    "Количество"
)


tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=15
)


tree.heading(
    "ID",
    text="ID"
)

tree.heading(
    "Название",
    text="Название",
    command=lambda: sort_products("Название")
)

tree.heading(
    "Категория",
    text="Категория"
)

tree.heading(
    "Цена",
    text="Цена",
    command=lambda: sort_products("Цена")
)

tree.heading(
    "Количество",
    text="Количество",
    command=lambda: sort_products("Количество")
)


tree.column(
    "ID",
    width=50,
    anchor="center"
)

tree.column(
    "Название",
    width=180,
    anchor="w"
)

tree.column(
    "Категория",
    width=150,
    anchor="w"
)

tree.column(
    "Цена",
    width=130,
    anchor="center"
)

tree.column(
    "Количество",
    width=100,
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


edit_frame = tk.Frame(
    root,
    bg=BG
)
edit_frame.pack(pady=20)


price_label = tk.Label(
    edit_frame,
    text="Новая цена:",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=TEXT
)
price_label.grid(
    row=0,
    column=0,
    padx=5
)


price_entry = tk.Entry(
    edit_frame,
    font=("Arial", 11),
    width=15
)
price_entry.grid(
    row=0,
    column=1,
    padx=5
)


change_price_button = tk.Button(
    edit_frame,
    text="Изменить цену",
    command=change_price,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
change_price_button.grid(
    row=0,
    column=2,
    padx=5
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=5)


delete_button = tk.Button(
    buttons_frame,
    text="Удалить товар",
    command=delete_product,
    font=("Arial", 10, "bold"),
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
    text="Добавить товар",
    command=add_product,
    font=("Arial", 10, "bold"),
    bg=GREEN,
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


total_label = tk.Label(
    root,
    text="Выбрано товаров: 0    Общая стоимость: 0 тг",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=PURPLE
)
total_label.pack(pady=20)


update_table()

root.mainloop()