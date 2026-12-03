import tkinter as tk
from tkinter import messagebox


# Главное окно
root = tk.Tk()
root.title("Оформление заказа")
root.geometry("600x850")
root.resizable(False, False)


# Товары и цены
products = {
    "Ноутбук": 350000,
    "Смартфон": 250000,
    "Планшет": 180000,
    "Наушники": 50000
}


# Переменные Tkinter
product_var = tk.StringVar(value="")
quantity_var = tk.StringVar()

delivery_var = tk.BooleanVar(value=False)
packaging_var = tk.BooleanVar(value=False)
warranty_var = tk.BooleanVar(value=False)

payment_var = tk.StringVar(value="Банковская карта")


# Заголовок
tk.Label(
    root,
    text="Оформление заказа",
    font=("Arial", 18, "bold")
).pack(pady=15)


# Выбор товара
tk.Label(
    root,
    text="Выберите товар:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40)


for product, price in products.items():
    tk.Radiobutton(
        root,
        text=f"{product} — {price:,} ₸".replace(",", " "),
        variable=product_var,
        value=product
    ).pack(anchor="w", padx=60, pady=3)


# Количество
quantity_frame = tk.Frame(root)
quantity_frame.pack(pady=10)

tk.Label(
    quantity_frame,
    text="Количество:"
).pack(side="left", padx=5)

tk.Entry(
    quantity_frame,
    textvariable=quantity_var,
    width=10
).pack(side="left", padx=5)


# Дополнительные услуги
tk.Label(
    root,
    text="Дополнительные услуги:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40, pady=(10, 5))


tk.Checkbutton(
    root,
    text="Доставка (+2000 ₸)",
    variable=delivery_var
).pack(anchor="w", padx=60, pady=3)


tk.Checkbutton(
    root,
    text="Подарочная упаковка (+1000 ₸)",
    variable=packaging_var
).pack(anchor="w", padx=60, pady=3)


tk.Checkbutton(
    root,
    text="Расширенная гарантия (+15 000 ₸)",
    variable=warranty_var
).pack(anchor="w", padx=60, pady=3)


# Способ оплаты
tk.Label(
    root,
    text="Способ оплаты:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40, pady=(10, 5))


tk.Radiobutton(
    root,
    text="Банковская карта",
    variable=payment_var,
    value="Банковская карта"
).pack(anchor="w", padx=60, pady=2)


tk.Radiobutton(
    root,
    text="Наличные",
    variable=payment_var,
    value="Наличные"
).pack(anchor="w", padx=60, pady=2)


tk.Radiobutton(
    root,
    text="Kaspi",
    variable=payment_var,
    value="Kaspi"
).pack(anchor="w", padx=60, pady=2)


# Функция оформления заказа
def make_order():
    product = product_var.get()

    # Проверяем товар
    if not product:
        messagebox.showerror(
            "Ошибка",
            "Выберите товар."
        )
        return

    # Проверяем количество
    try:
        quantity = int(quantity_var.get())

        if quantity <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Количество должно быть положительным числом."
        )
        return

    # Стоимость товара
    price = products[product]
    product_cost = price * quantity

    # Дополнительные услуги
    delivery_cost = 2000 if delivery_var.get() else 0
    packaging_cost = 1000 if packaging_var.get() else 0
    warranty_cost = 15000 if warranty_var.get() else 0

    # Итог
    total = (
        product_cost
        + delivery_cost
        + packaging_cost
        + warranty_cost
    )

    # Формируем результат
    result = (
        f"Ваш заказ\n\n"
        f"Товар: {product}\n"
        f"Количество: {quantity}\n"
        f"Стоимость товара: {product_cost:,} ₸\n"
        f"Доставка: {delivery_cost:,} ₸\n"
        f"Упаковка: {packaging_cost:,} ₸\n"
        f"Гарантия: {warranty_cost:,} ₸\n"
        f"Способ оплаты: {payment_var.get()}\n"
        f"Итого: {total:,} ₸"
    ).replace(",", " ")

    result_label.config(text=result)

    # Сообщение об успешном заказе
    messagebox.showinfo(
        "Заказ",
        "Заказ успешно оформлен!"
    )


# Очистка формы
def clear_form():
    product_var.set("")
    quantity_var.set("")

    delivery_var.set(False)
    packaging_var.set(False)
    warranty_var.set(False)

    payment_var.set("Банковская карта")

    result_label.config(text="")


# Кнопки
buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=15)


tk.Button(
    buttons_frame,
    text="Оформить заказ",
    width=18,
    command=make_order
).pack(side="left", padx=5)


tk.Button(
    buttons_frame,
    text="Очистить форму",
    width=18,
    command=clear_form
).pack(side="left", padx=5)


# Результат
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    justify="left",
    anchor="w"
)
result_label.pack(
    padx=40,
    pady=10,
    anchor="w"
)


root.mainloop()