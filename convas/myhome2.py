
import tkinter as tk
import random

root = tk.Tk()
root.title("Поймай фигуру")
root.geometry("640x430")
root.resizable(False, False)

# Создаем игровое поле
canvas = tk.Canvas(
    root,
    width=600,
    height=350,
    bg="white"
)
canvas.pack(pady=10)

# Переменные игры
score = 0
time_left = 30
circle_size = 60
game_over = False

# Отображаем счет
score_text = canvas.create_text(
    80, 25,
    text="Очки: 0",
    font=("Arial", 16, "bold"),
    fill="blue"
)

# Отображаем время
time_text = canvas.create_text(
    520, 25,
    text="Время: 30",
    font=("Arial", 16, "bold"),
    fill="red"
)

# Инструкция
canvas.create_text(
    300, 55,
    text="Нажимай на круг, чтобы заработать очки!",
    font=("Arial", 12),
    fill="black"
)

# Создаем круг
circle = canvas.create_oval(
    270, 140, 330, 200,
    fill="green",
    outline="darkgreen",
    width=2,
    tags="target"
)


# Перемещение круга в случайное место
def move_circle():
    x = random.randint(20, 600 - circle_size - 20)
    y = random.randint(80, 350 - circle_size - 20)

    canvas.coords(
        circle,
        x, y,
        x + circle_size,
        y + circle_size
    )


# Нажатие на круг
def catch_circle(event):
    global score

    if game_over:
        return

    score = score + 1

    canvas.itemconfigure(
        score_text,
        text="Очки: " + str(score)
    )

    move_circle()


# Уменьшение размера круга
def shrink_circle():
    global circle_size

    circle_size = max(20, circle_size - 5)
    move_circle()


# Таймер игры
def update_timer():
    global time_left

    if game_over:
        return

    time_left = time_left - 1

    canvas.itemconfigure(
        time_text,
        text="Время: " + str(time_left)
    )

    # Каждые 5 секунд уменьшаем круг
    if time_left > 0 and time_left % 5 == 0:
        shrink_circle()

    if time_left > 0:
        root.after(1000, update_timer)
    else:
        end_game()


# Завершение игры
def end_game():
    global game_over

    game_over = True

    # Удаляем круг, чтобы нельзя было получить очки
    canvas.delete("target")

    # Показываем результат
    canvas.create_text(
        300, 175,
        text="Время вышло!\nВаш результат: " + str(score),
        font=("Arial", 22, "bold"),
        fill="blue"
    )


# Обрабатываем нажатие на круг
canvas.tag_bind(
    "target",
    "<Button-1>",
    catch_circle
)

# Запускаем таймер на 30 секунд
root.after(1000, update_timer)

root.mainloop()
