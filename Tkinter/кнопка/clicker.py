import tkinter as tk
from tkinter import messagebox


# Очки
score = 0

# Чтобы сообщение о 50 очках показалось только один раз
bonus_shown = False


# Функция добавления очков
def add_score(amount=1):
    global score, bonus_shown

    score += amount

    score_label.config(
        text=f"Очки: {score}"
    )

    # Поздравление при достижении 50 очков
    if score >= 50 and not bonus_shown:
        bonus_shown = True

        messagebox.showinfo(
            "Поздравление",
            "Поздравляем! Вы набрали 50 очков!"
        )


# +5
def add_five():
    # +5 можно использовать только если есть очки
    if score > 0:
        add_score(5)


# Сброс
def reset():
    global score, bonus_shown

    score = 0
    bonus_shown = False

    score_label.config(
        text="Очки: 0"
    )


# Выход
def exit_game(event=None):
    root.destroy()


# Главное окно
root = tk.Tk()
root.title("Кликер")
root.geometry("400x400")
root.resizable(False, False)


# Заголовок
title_label = tk.Label(
    root,
    text="КЛИКЕР",
    font=("Arial", 24, "bold")
)
title_label.pack(pady=25)


# Очки
score_label = tk.Label(
    root,
    text="Очки: 0",
    font=("Arial", 18)
)
score_label.pack(pady=10)


# Главная кнопка
main_button = tk.Button(
    root,
    text="НАЖМИ МЕНЯ",
    width=20,
    height=3,
    font=("Arial", 14, "bold"),
    command=add_score
)
main_button.pack(pady=20)


# Кнопки +1, +5 и Сбросить
buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=10)


plus_one_button = tk.Button(
    buttons_frame,
    text="+1",
    width=8,
    command=lambda: add_score(1)
)
plus_one_button.pack(side="left", padx=5)


plus_five_button = tk.Button(
    buttons_frame,
    text="+5",
    width=8,
    command=add_five
)
plus_five_button.pack(side="left", padx=5)


reset_button = tk.Button(
    buttons_frame,
    text="Сбросить",
    width=10,
    command=reset
)
reset_button.pack(side="left", padx=5)


# Левая кнопка мыши по главной кнопке
main_button = tk.Button(
    root,
    text="НАЖМИ МЕНЯ",
    width=20,
    height=3,
    font=("Arial", 14, "bold")
)
main_button.pack(pady=20)

main_button.bind(
    "<Button-1>",
    lambda event: add_score()
)

# R = сброс
root.bind(
    "<r>",
    lambda event: reset()
)

# Escape = выход
root.bind(
    "<Escape>",
    exit_game
)


root.mainloop()