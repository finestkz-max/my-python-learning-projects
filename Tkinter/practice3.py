import tkinter as tk
from tkinter import messagebox


# Главное окно
root = tk.Tk()
root.title("Мини-калькулятор стоимости заказа")
root.geometry("500x650")
root.resizable(False, False)


# Переменные
product_var = tk.StringVar()
price_var = tk.StringVar()
quantity_var = tk.StringVar()

delivery_var = tk.BooleanVar(value=False)
discount_var = tk.BooleanVar(value=False)

payment_var = tk.StringVar(value="Наличные")


# Заголовок
tk.Label(
    root,
    text="Расчёт стоимости заказа",
    font=("Arial", 16, "bold")
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=20
)


# Название товара
tk.Label(
    root,
    text="Название товара:"
).grid(
    row=1,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

product_entry = tk.Entry(
    root,
    textvariable=product_var,
    width=30
)
product_entry.grid(
    row=1,
    column=1,
    padx=20,
    pady=10
)


# Цена
tk.Label(
    root,
    text="Цена товара:"
).grid(
    row=2,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

price_entry = tk.Entry(
    root,
    textvariable=price_var,
    width=30
)
price_entry.grid(
    row=2,
    column=1,
    padx=20,
    pady=10
)


# Количество
tk.Label(
    root,
    text="Количество:"
).grid(
    row=3,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

quantity_entry = tk.Entry(
    root,
    textvariable=quantity_var,
    width=30
)
quantity_entry.grid(
    row=3,
    column=1,
    padx=20,
    pady=10
)


# Дополнительные услуги
delivery_check = tk.Checkbutton(
    root,
    text="Доставка (+1000 ₸)",
    variable=delivery_var
)
delivery_check.grid(
    row=4,
    column=0,
    columnspan=2,
    pady=5
)


discount_check = tk.Checkbutton(
    root,
    text="Скидка 10%",
    variable=discount_var
)
discount_check.grid(
    row=5,
    column=0,
    columnspan=2,
    pady=5
)


# Способ оплаты
tk.Label(
    root,
    text="Способ оплаты:",
    font=("Arial", 11, "bold")
).grid(
    row=6,
    column=0,
    columnspan=2,
    pady=(15, 5)
)


tk.Radiobutton(
    root,
    text="Наличные",
    variable=payment_var,
    value="Наличные"
).grid(
    row=7,
    column=0,
    columnspan=2
)


tk.Radiobutton(
    root,
    text="Банковская карта",
    variable=payment_var,
    value="Банковская карта"
).grid(
    row=8,
    column=0,
    columnspan=2
)


tk.Radiobutton(
    root,
    text="Онлайн-оплата",
    variable=payment_var,
    value="Онлайн-оплата"
).grid(
    row=9,
    column=0,
    columnspan=2
)


# Функция расчёта
def calculate():
    product = product_var.get().strip()

    try:
        price = float(price_var.get())
        quantity = int(quantity_var.get())

        if price < 0 or quantity <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Цена и количество должны быть числами."
        )
        return

    if not product:
        messagebox.showerror(
            "Ошибка",
            "Введите название товара."
        )
        return

    # Основная стоимость
    total = price * quantity

    # Доставка
    if delivery_var.get():
        total += 1000

    # Скидка
    if discount_var.get():
        total *= 0.9

    delivery_text = (
        "Да" if delivery_var.get() else "Нет"
    )

    discount_text = (
        "Да" if discount_var.get() else "Нет"
    )

    payment = payment_var.get()

    result = (
        f"Товар: {product}\n"
        f"Цена: {price:g} ₸\n"
        f"Количество: {quantity}\n"
        f"Доставка: {delivery_text}\n"
        f"Скидка: {discount_text}\n"
        f"Способ оплаты: {payment}\n"
        f"Итого: {total:.2f} ₸"
    )

    result_label.config(text=result)


# Кнопка расчёта
tk.Button(
    root,
    text="Рассчитать",
    width=20,
    command=calculate
).grid(
    row=10,
    column=0,
    columnspan=2,
    pady=20
)


# Результат
result_label = tk.Label(
    root,
    text="",
    justify="left",
    font=("Arial", 11)
)
result_label.grid(
    row=11,
    column=0,
    columnspan=2,
    pady=10
)


root.mainloop()