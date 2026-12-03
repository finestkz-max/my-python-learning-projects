import tkinter as tk
from tkinter import messagebox


# Функция расчёта
def calculate():
    try:
        price = float(price_entry.get())
        quantity = int(quantity_entry.get())

        if price < 0 or quantity < 0:
            raise ValueError

        total = price * quantity

        result_label.config(
            text=f"Итого: {total:g} тг"
        )

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите корректные данные."
        )


# Функция очистки
def clear():
    price_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    result_label.config(text="Итого: ")


# Создаём окно
root = tk.Tk()
root.title("Покупка товара")
root.geometry("400x250")
root.resizable(False, False)


# Цена
tk.Label(
    root,
    text="Цена товара:"
).grid(row=0, column=0, padx=10, pady=15, sticky="e")

price_entry = tk.Entry(root)
price_entry.grid(row=0, column=1, padx=10, pady=15)


# Количество
tk.Label(
    root,
    text="Количество:"
).grid(row=1, column=0, padx=10, pady=10, sticky="e")

quantity_entry = tk.Entry(root)
quantity_entry.grid(row=1, column=1, padx=10, pady=10)


# Рассчитать
calculate_button = tk.Button(
    root,
    text="Рассчитать",
    command=calculate
)
calculate_button.grid(row=2, column=0, padx=10, pady=15)


# Очистить
clear_button = tk.Button(
    root,
    text="Очистить",
    command=clear
)
clear_button.grid(row=2, column=1, padx=10, pady=15)


# Результат
result_label = tk.Label(
    root,
    text="Итого: ",
    font=("Arial", 12, "bold")
)
result_label.grid(
    row=3,
    column=0,
    columnspan=2,
    pady=10
)


root.mainloop()