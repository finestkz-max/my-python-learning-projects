
import tkinter as tk

root = tk.Tk()
root.title("Движущийся мяч")
root.geometry("660x420")
root.resizable(False, False)

# Создаем игровое поле
canvas = tk.Canvas(
    root,
    width=600,
    height=300,
    bg="white"
)
canvas.pack(pady=10)

# Границы игрового поля
canvas.create_rectangle(
    5, 5, 595, 295,
    outline="black",
    width=3
)

# Создаем мяч
ball = canvas.create_oval(
    30, 130, 60, 160,
    fill="red",
    outline="darkred",
    width=2
)

# Создаем препятствия
obstacle1 = canvas.create_rectangle(
    200, 70, 235, 180,
    fill="gray",
    outline="black"
)

obstacle2 = canvas.create_rectangle(
    390, 130, 425, 240,
    fill="gray",
    outline="black"
)

obstacles = [obstacle1, obstacle2]

# Скорость и направление мяча
dx = 4
dy = 3

running = False
after_id = None


# Проверяем столкновение с препятствием
def touches_obstacle(coords):
    x1, y1, x2, y2 = coords

    for obstacle in obstacles:
        ox1, oy1, ox2, oy2 = canvas.coords(obstacle)

        if (x2 >= ox1 and x1 <= ox2 and
                y2 >= oy1 and y1 <= oy2):
            return True

    return False


# Движение мяча влево
def move_left():
    coords = canvas.coords(ball)

    new_coords = [
        coords[0] - 20,
        coords[1],
        coords[2] - 20,
        coords[3]
    ]

    if new_coords[0] >= 10 and not touches_obstacle(new_coords):
        canvas.coords(ball, *new_coords)


# Движение мяча вправо
def move_right():
    coords = canvas.coords(ball)

    new_coords = [
        coords[0] + 20,
        coords[1],
        coords[2] + 20,
        coords[3]
    ]

    if new_coords[2] <= 590 and not touches_obstacle(new_coords):
        canvas.coords(ball, *new_coords)


# Автоматическое движение мяча
def move_ball():
    global dx, dy, after_id

    if not running:
        return

    coords = canvas.coords(ball)

    x1, y1, x2, y2 = coords

    new_x1 = x1 + dx
    new_y1 = y1 + dy
    new_x2 = x2 + dx
    new_y2 = y2 + dy

    # Отскок от левой и правой границ
    if new_x1 < 10 or new_x2 > 590:
        dx = -dx
        new_x1 = x1
        new_x2 = x2

    # Отскок от верхней и нижней границ
    if new_y1 < 10 or new_y2 > 290:
        dy = -dy
        new_y1 = y1
        new_y2 = y2

    new_coords = [
        new_x1,
        new_y1,
        new_x2,
        new_y2
    ]

    # При столкновении с препятствием меняем направление
    if touches_obstacle(new_coords):
        dx = -dx
        dy = -dy
        new_coords = coords

    canvas.coords(ball, *new_coords)

    # Повторяем движение
    after_id = root.after(20, move_ball)


# Запуск движения
def start_ball():
    global running

    if not running:
        running = True
        move_ball()


# Возврат мяча в исходное положение
def reset_ball():
    global running, dx, dy, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

    canvas.coords(ball, 30, 130, 60, 160)

    dx = 4
    dy = 3


# Кнопки управления
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

left_button = tk.Button(
    button_frame,
    text="Влево",
    width=10,
    command=move_left
)
left_button.pack(side="left", padx=5)

right_button = tk.Button(
    button_frame,
    text="Вправо",
    width=10,
    command=move_right
)
right_button.pack(side="left", padx=5)

start_button = tk.Button(
    button_frame,
    text="Старт",
    width=10,
    command=start_ball
)
start_button.pack(side="left", padx=5)

reset_button = tk.Button(
    button_frame,
    text="Сброс",
    width=10,
    command=reset_ball
)
reset_button.pack(side="left", padx=5)

root.mainloop()
