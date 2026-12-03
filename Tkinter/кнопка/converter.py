import tkinter as tk
from tkinter import messagebox


# Курсы валют относительно тенге
USD_RATE = 540
EUR_RATE = 630
RUB_RATE = 6


# Конвертация из тенге
def convert_to_currency(currency):
    try:
        tenge = float(tenge_entry.get())

        if tenge < 0:
            raise ValueError

        if currency == "USD":
            result = tenge / USD_RATE
        elif currency == "EUR":
            result = tenge / EUR_RATE
        else:
            result = tenge / RUB_RATE

        result_label.config(
            text=f"Результат: {result:.2f} {currency}"
        )

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите корректную сумму."
        )


# Обратная конвертация в тенге
def convert_to_tenge(currency):
    try:
        amount = float(currency_entry.get())

        if amount < 0:
            raise ValueError

        if currency == "USD":
            result = amount * USD_RATE
        elif currency == "EUR":
            result = amount * EUR_RATE
        else:
            result = amount * RUB_RATE

        result_label.config(
            text=f"Результат: {result:.2f} тг"
        )

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите корректную сумму."
        )


# Очистка
def clear():
    tenge_entry.delete(0, tk.END)
    currency_entry.delete(0, tk.END)
    result_label.config(text="Результат: 0.00")


# Создаём окно
root = tk.Tk()
root.title("Конвертер валют")
root.geometry("500x350")
root.resizable(False, False)


# Сумма в тенге
tk.Label(
    root,
    text="Сумма в тенге:"
).grid(row=0, column=0, padx=10, pady=15)

tenge_entry = tk.Entry(root, width=25)
tenge_entry.grid(row=0, column=1, padx=10, pady=15)


# Кнопки валют
tk.Button(
    root,
    text="USD",
    width=10,
    command=lambda: convert_to_currency("USD")
).grid(row=1, column=0, pady=10)

tk.Button(
    root,
    text="EUR",
    width=10,
    command=lambda: convert_to_currency("EUR")
).grid(row=1, column=1, pady=10)

tk.Button(
    root,
    text="RUB",
    width=10,
    command=lambda: convert_to_currency("RUB")
).grid(row=1, column=2, pady=10)


# Результат
result_label = tk.Label(
    root,
    text="Результат: 0.00",
    font=("Arial", 14, "bold")
)
result_label.grid(
    row=2,
    column=0,
    columnspan=3,
    pady=20
)


# Обратная конвертация
tk.Label(
    root,
    text="Обратная конвертация:"
).grid(
    row=3,
    column=0,
    columnspan=3,
    pady=5
)

currency_entry = tk.Entry(root, width=25)
currency_entry.grid(
    row=4,
    column=0,
    columnspan=3,
    pady=5
)


tk.Button(
    root,
    text="USD → ТГ",
    command=lambda: convert_to_tenge("USD")
).grid(row=5, column=0, pady=10)

tk.Button(
    root,
    text="EUR → ТГ",
    command=lambda: convert_to_tenge("EUR")
).grid(row=5, column=1, pady=10)

tk.Button(
    root,
    text="RUB → ТГ",
    command=lambda: convert_to_tenge("RUB")
).grid(row=5, column=2, pady=10)


# Очистить
tk.Button(
    root,
    text="Очистить",
    width=15,
    command=clear
).grid(
    row=6,
    column=0,
    columnspan=3,
    pady=10
)


root.mainloop()