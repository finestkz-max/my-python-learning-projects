import tkinter as tk
import random


# Начальные очки
score = 0


# Функция перемещения кнопки
def move_button():
    global score

    score += 1
    score_label.config(text=f"Очки: {score}")

    # Случайный размер кнопки
    width = random.randint(8, 16)
    height = random.randint(1, 2)

    button.config(
        width=width,
        height=height
    )

    # Получаем размеры кнопки
    button.update_idletasks()

    button_width = button.winfo_width()
    button_height = button.winfo_height()

    # Размер игрового поля
    field_width = 600
    field_height = 400

    # Случайные координаты внутри границ
    x = random.randint(
        0,
        max(0, field_width - button_width)
    )

    y = random.randint(
        50,
        max(50, field_height - button_height)
    )

    button.place(x=x, y=y)


# Функция начала заново
def restart():
    global score

    score = 0
    score_label.config(text="Очки: 0")

    button.config(
        text="Нажми меня!",
        width=12,
        height=2
    )

    move_button()


# Создаём окно
root = tk.Tk()
root.title("Нажми на кнопку")
root.geometry("600x400")
root.resizable(False, False)


# Надпись с очками
score_label = tk.Label(
    root,
    text="Очки: 0",
    font=("Arial", 16, "bold")
)
score_label.pack(pady=10)


# Кнопка игры
button = tk.Button(
    root,
    text="Нажми меня!",
    width=12,
    height=2,
    command=move_button
)

button.place(x=250, y=150)


# Кнопка Начать заново
restart_button = tk.Button(
    root,
    text="Начать заново",
    command=restart
)
restart_button.pack(side="bottom", pady=15)


root.mainloop()