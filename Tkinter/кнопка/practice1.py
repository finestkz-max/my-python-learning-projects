import tkinter as tk

# Начальное количество нажатий
count = 0


# Функция увеличения счётчика
def increase():
    global count

    count += 1
    label.config(text=f"Количество нажатий: {count}")

    # После 10 нажатий отключаем кнопку
    if count >= 10:
        plus_button.config(state="disabled")


# Функция сброса
def reset():
    global count

    count = 0
    label.config(text="Количество нажатий: 0")

    # Снова включаем кнопку +1
    plus_button.config(state="normal")


# Функция выхода
def exit_app():
    root.destroy()


# Создаём окно
root = tk.Tk()
root.title("Счётчик")
root.geometry("300x250")
root.resizable(False, False)


# Надпись
label = tk.Label(
    root,
    text="Количество нажатий: 0",
    font=("Arial", 14)
)
label.pack(pady=25)


# Кнопка +1
plus_button = tk.Button(
    root,
    text="+1",
    width=15,
    command=increase
)
plus_button.pack(pady=5)


# Кнопка Сбросить
reset_button = tk.Button(
    root,
    text="Сбросить",
    width=15,
    command=reset
)
reset_button.pack(pady=5)


# Кнопка Выход
exit_button = tk.Button(
    root,
    text="Выход",
    width=15,
    command=exit_app
)
exit_button.pack(pady=5)


root.mainloop()