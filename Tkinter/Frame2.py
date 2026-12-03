import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.title("Каталог товаров")
root.geometry("650x550")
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
    text="Каталог товаров",
    font=("Arial", 22, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.pack(pady=20)


category_label = tk.Label(
    root,
    text="Выберите категорию:",
    font=("Arial", 12, "bold"),
    fg=TEXT,
    bg=BG
)
category_label.pack(pady=5)


category_var = tk.StringVar()

category_combo = ttk.Combobox(
    root,
    textvariable=category_var,
    values=[
        "Ноутбуки",
        "Смартфоны",
        "Планшеты",
        "Мониторы"
    ],
    state="readonly",
    font=("Arial", 11),
    width=30
)
category_combo.pack(pady=10)


products = {
    "Ноутбуки": [
        "MacBook Air M3",
        "ASUS Vivobook 15",
        "Lenovo IdeaPad 5",
        "HP Pavilion 15",
        "Acer Aspire 5",
        "Dell Inspiron 15"
    ],
    "Смартфоны": [
        "Samsung Galaxy S25",
        "iPhone 16 Pro",
        "Xiaomi 15",
        "Google Pixel 9",
        "OnePlus 13",
        "Honor Magic 7"
    ],
    "Планшеты": [
        "iPad Air",
        "Samsung Galaxy Tab S10",
        "Xiaomi Pad 7",
        "Huawei MatePad",
        "Lenovo Tab P12"
    ],
    "Мониторы": [
        "LG UltraGear",
        "Samsung Odyssey",
        "ASUS TUF Gaming",
        "Dell UltraSharp",
        "AOC Gaming"
    ]
}


list_frame = tk.Frame(
    root,
    bg=BG
)
list_frame.pack(pady=15)


product_listbox = tk.Listbox(
    list_frame,
    font=("Arial", 12),
    width=45,
    height=10,
    bg=WHITE,
    fg=TEXT,
    selectbackground=LIGHT_PURPLE,
    selectforeground=TEXT
)
product_listbox.grid(row=0, column=0)


scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=product_listbox.yview
)
scrollbar.grid(row=0, column=1, sticky="ns")


product_listbox.config(
    yscrollcommand=scrollbar.set
)


def update_products(event=None):
    category = category_var.get()

    product_listbox.delete(0, tk.END)

    if category in products:
        for product in products[category]:
            product_listbox.insert(tk.END, product)

    result_label.config(
        text="Выберите товар из списка",
        fg=PURPLE
    )


category_combo.bind(
    "<<ComboboxSelected>>",
    update_products
)


def select_product():
    selected = product_listbox.curselection()

    if not selected:
        result_label.config(
            text="Сначала выберите товар",
            fg=RED
        )
        return

    product = product_listbox.get(selected[0])
    category = category_var.get()

    result_label.config(
        text=f"Вы выбрали: {product}\nКатегория: {category}",
        fg=GREEN
    )


select_button = tk.Button(
    root,
    text="Выбрать",
    command=select_product,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=25,
    pady=8
)
select_button.pack(pady=15)


result_label = tk.Label(
    root,
    text="Выберите категорию",
    font=("Arial", 12, "bold"),
    fg=PURPLE,
    bg=BG,
    justify="center"
)
result_label.pack(pady=10)


root.mainloop()