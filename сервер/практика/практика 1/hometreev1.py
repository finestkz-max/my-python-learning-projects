import tkinter as tk
from tkinter import ttk, messagebox


root = tk.Tk()
root.title("Учёт товаров на складе")
root.geometry("1000x750")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"
ORANGE = "#E69500"

root.configure(bg=BG)


products = [
    ["A001", "Ноутбук", "Электроника", 450000, 5],
    ["A002", "Мышь", "Периферия", 12000, 20],
    ["A003", "Клавиатура", "Периферия", 25000, 15],
    ["A004", "Монитор", "Электроника", 180000, 8],
    ["A005", "Наушники", "Аудио", 35000, 12],
    ["A006", "Принтер", "Оргтехника", 95000, 4],
    ["A007", "Веб-камера", "Аксессуары", 28000, 10],
    ["A008", "Микрофон", "Аудио", 42000, 0],
    ["A009", "Флешка", "Носители", 8000, 30],
    ["A010", "SSD", "Комплектующие", 55000, 7],
]

sort_directions = {
    "Название": False,
    "Цена": False,
    "Количество": False,
    "Стоимость": False
}


def get_status(quantity):
    if quantity == 0:
        return "Нет на складе"
    elif quantity <= 5:
        return "Мало"
    else:
        return "В наличии"


def refresh_table():
    for item in tree.get_children():
        tree.delete(item)

    for product in products:
        article = product[0]
        name = product[1]
        category = product[2]
        price = product[3]
        quantity = product[4]
        cost = price * quantity
        status = get_status(quantity)

        tree.insert(
            "",
            tk.END,
            values=(
                article,
                name,
                category,
                price,
                quantity,
                cost,
                status
            )
        )

    update_totals()


def update_totals():
    total_quantity = sum(
        product[4]
        for product in products
    )

    positions = len(products)

    total_cost = sum(
        product[3] * product[4]
        for product in products
    )

    quantity_label.config(
        text=f"Количество товаров: {total_quantity}"
    )

    positions_label.config(
        text=f"Позиций на складе: {positions}"
    )

    total_cost_label.config(
        text=f"Общая стоимость: {total_cost:,} тг".replace(",", " ")
    )


def clear_fields():
    article_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)


def add_product():
    article = article_entry.get().strip()
    name = name_entry.get().strip()
    category = category_entry.get().strip()
    price_text = price_entry.get().strip()
    quantity_text = quantity_entry.get().strip()

    if not article or not name or not category or not price_text or not quantity_text:
        messagebox.showwarning(
            "Ошибка",
            "Заполните все поля."
        )
        return

    if not price_text.isdigit() or not quantity_text.isdigit():
        messagebox.showwarning(
            "Ошибка",
            "Цена и количество должны быть числами."
        )
        return

    price = int(price_text)
    quantity = int(quantity_text)

    if price <= 0:
        messagebox.showwarning(
            "Ошибка",
            "Цена должна быть больше 0."
        )
        return

    if quantity < 0:
        messagebox.showwarning(
            "Ошибка",
            "Количество не может быть отрицательным."
        )
        return

    for product in products:
        if product[0] == article:
            messagebox.showwarning(
                "Ошибка",
                "Товар с таким артикулом уже существует."
            )
            return

    products.append([
        article,
        name,
        category,
        price,
        quantity
    ])

    refresh_table()
    clear_fields()

    info_label.config(
        text="Товар добавлен.",
        fg=GREEN
    )


def delete_product():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Удаление",
            "Выберите товар."
        )
        return

    selected_articles = []

    for item in selected:
        values = tree.item(item, "values")
        selected_articles.append(values[0])

    products[:] = [
        product
        for product in products
        if product[0] not in selected_articles
    ]

    refresh_table()
    clear_fields()

    info_label.config(
        text="Выбранные товары удалены.",
        fg=GREEN
    )


def load_selected(event=None):
    selected = tree.selection()

    if not selected:
        return

    item = selected[0]
    values = tree.item(item, "values")

    article_entry.delete(0, tk.END)
    article_entry.insert(0, values[0])

    name_entry.delete(0, tk.END)
    name_entry.insert(0, values[1])

    category_entry.delete(0, tk.END)
    category_entry.insert(0, values[2])

    price_entry.delete(0, tk.END)
    price_entry.insert(0, values[3])

    quantity_entry.delete(0, tk.END)
    quantity_entry.insert(0, values[4])

    info_label.config(
        text=f"Выбран товар: {values[1]}",
        fg=TEXT
    )


def edit_product():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Изменение",
            "Выберите товар."
        )
        return

    price_text = price_entry.get().strip()
    quantity_text = quantity_entry.get().strip()

    if not price_text.isdigit() or not quantity_text.isdigit():
        messagebox.showwarning(
            "Ошибка",
            "Цена и количество должны быть числами."
        )
        return

    price = int(price_text)
    quantity = int(quantity_text)

    if price <= 0:
        messagebox.showwarning(
            "Ошибка",
            "Цена должна быть больше 0."
        )
        return

    if quantity < 0:
        messagebox.showwarning(
            "Ошибка",
            "Количество не может быть отрицательным."
        )
        return

    item = selected[0]
    values = tree.item(item, "values")
    article = values[0]

    for product in products:
        if product[0] == article:
            product[3] = price
            product[4] = quantity
            break

    refresh_table()

    info_label.config(
        text="Цена и количество изменены.",
        fg=GREEN
    )


def sort_products(column):
    indexes = {
        "Название": 1,
        "Цена": 3,
        "Количество": 4
    }

    if column == "Стоимость":
        reverse = sort_directions[column]

        products.sort(
            key=lambda product: product[3] * product[4],
            reverse=reverse
        )
    else:
        index = indexes[column]
        reverse = sort_directions[column]

        if column == "Название":
            products.sort(
                key=lambda product: product[index].lower(),
                reverse=reverse
            )
        else:
            products.sort(
                key=lambda product: product[index],
                reverse=reverse
            )

    sort_directions[column] = not sort_directions[column]

    refresh_table()


title = tk.Label(
    root,
    text="Учёт товаров на складе",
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
    padx=25,
    fill="x"
)


columns = (
    "Артикул",
    "Название",
    "Категория",
    "Цена",
    "Количество",
    "Стоимость",
    "Статус"
)


tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=13,
    selectmode="extended"
)


tree.heading(
    "Артикул",
    text="Артикул"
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

tree.heading(
    "Стоимость",
    text="Стоимость",
    command=lambda: sort_products("Стоимость")
)

tree.heading(
    "Статус",
    text="Статус"
)


tree.column(
    "Артикул",
    width=80,
    anchor="center"
)

tree.column(
    "Название",
    width=160
)

tree.column(
    "Категория",
    width=140
)

tree.column(
    "Цена",
    width=100,
    anchor="center"
)

tree.column(
    "Количество",
    width=100,
    anchor="center"
)

tree.column(
    "Стоимость",
    width=120,
    anchor="center"
)

tree.column(
    "Статус",
    width=150,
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
    padx=25,
    pady=15,
    fill="x"
)


article_label = tk.Label(
    form_frame,
    text="Артикул:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
)
article_label.grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)

article_entry = tk.Entry(
    form_frame,
    width=14,
    font=("Arial", 10)
)
article_entry.grid(
    row=0,
    column=1,
    padx=5
)


name_label = tk.Label(
    form_frame,
    text="Название:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
)
name_label.grid(
    row=0,
    column=2,
    padx=5
)

name_entry = tk.Entry(
    form_frame,
    width=18,
    font=("Arial", 10)
)
name_entry.grid(
    row=0,
    column=3,
    padx=5
)


category_label = tk.Label(
    form_frame,
    text="Категория:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
)
category_label.grid(
    row=0,
    column=4,
    padx=5
)

category_entry = tk.Entry(
    form_frame,
    width=16,
    font=("Arial", 10)
)
category_entry.grid(
    row=0,
    column=5,
    padx=5
)


price_label = tk.Label(
    form_frame,
    text="Цена:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
)
price_label.grid(
    row=1,
    column=0,
    padx=5,
    pady=10
)

price_entry = tk.Entry(
    form_frame,
    width=14,
    font=("Arial", 10)
)
price_entry.grid(
    row=1,
    column=1,
    padx=5
)


quantity_label = tk.Label(
    form_frame,
    text="Количество:",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=TEXT
)
quantity_label.grid(
    row=1,
    column=2,
    padx=5
)

quantity_entry = tk.Entry(
    form_frame,
    width=18,
    font=("Arial", 10)
)
quantity_entry.grid(
    row=1,
    column=3,
    padx=5
)


info_label = tk.Label(
    form_frame,
    text="Выберите товар для редактирования.",
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT
)
info_label.grid(
    row=1,
    column=4,
    columnspan=2,
    padx=5
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=5)


add_button = tk.Button(
    buttons_frame,
    text="Добавить товар",
    command=add_product,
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
    padx=5
)


edit_button = tk.Button(
    buttons_frame,
    text="Изменить",
    command=edit_product,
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
    padx=5
)


delete_button = tk.Button(
    buttons_frame,
    text="Удалить выбранные",
    command=delete_product,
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
    padx=5
)


clear_button = tk.Button(
    buttons_frame,
    text="Очистить поля",
    command=clear_fields,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=18,
    pady=8,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(
    row=0,
    column=3,
    padx=5
)


totals_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=12
)
totals_frame.pack(
    padx=25,
    pady=15,
    fill="x"
)


quantity_label = tk.Label(
    totals_frame,
    text="Количество товаров: 0",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
quantity_label.grid(
    row=0,
    column=0,
    padx=25
)


positions_label = tk.Label(
    totals_frame,
    text="Позиций на складе: 0",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
positions_label.grid(
    row=0,
    column=1,
    padx=25
)


total_cost_label = tk.Label(
    totals_frame,
    text="Общая стоимость: 0 тг",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=PURPLE
)
total_cost_label.grid(
    row=0,
    column=2,
    padx=25
)


refresh_table()

root.mainloop()