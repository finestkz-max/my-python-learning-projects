import tkinter as tk


# Цвета светофора
colors = ["red", "yellow", "green"]
current_color = 0
automatic = False


# Функция переключения цвета
def change_light(color):
    global current_color

    # Все выключаем
    canvas.itemconfig(red_light, fill="gray")
    canvas.itemconfig(yellow_light, fill="gray")
    canvas.itemconfig(green_light, fill="gray")

    # Включаем выбранный
    if color == "red":
        canvas.itemconfig(red_light, fill="red")
        current_color = 0

    elif color == "yellow":
        canvas.itemconfig(yellow_light, fill="yellow")
        current_color = 1

    elif color == "green":
        canvas.itemconfig(green_light, fill="green")
        current_color = 2


# Автоматический режим
def auto_mode():
    global automatic

    automatic = True
    automatic_light()


def automatic_light():
    global current_color, automatic

    if not automatic:
        return

    change_light(colors[current_color])

    current_color = (current_color + 1) % 3

    root.after(1000, automatic_light)


# Остановка автоматического режима
def stop_auto():
    global automatic
    automatic = False


# Создаём окно
root = tk.Tk()
root.title("Светофор")
root.geometry("300x500")
root.resizable(False, False)


# Холст
canvas = tk.Canvas(
    root,
    width=300,
    height=350
)
canvas.place(x=0, y=0)


# Корпус светофора
canvas.create_rectangle(
    80, 20, 220, 320,
    fill="black"
)


# Лампочки
red_light = canvas.create_oval(
    105, 40, 195, 130,
    fill="gray"
)

yellow_light = canvas.create_oval(
    105, 135, 195, 225,
    fill="gray"
)

green_light = canvas.create_oval(
    105, 230, 195, 320,
    fill="gray"
)


# Кнопки
tk.Button(
    root,
    text="Красный",
    width=10,
    command=lambda: change_light("red")
).place(x=20, y=360)

tk.Button(
    root,
    text="Жёлтый",
    width=10,
    command=lambda: change_light("yellow")
).place(x=105, y=360)

tk.Button(
    root,
    text="Зелёный",
    width=10,
    command=lambda: change_light("green")
).place(x=190, y=360)


# Автоматический режим
tk.Button(
    root,
    text="Автоматический режим",
    command=auto_mode
).place(x=75, y=415)


# Остановка
tk.Button(
    root,
    text="Остановить",
    command=stop_auto
).place(x=110, y=455)


# Начальное состояние
change_light("red")


root.mainloop()