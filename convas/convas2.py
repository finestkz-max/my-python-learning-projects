import tkinter as tk

root = tk.Tk()
root.title("Интерактивная сцена")
root.geometry("650x500")


BG = "#F2EFE8"
WHITE = "#FFFFFF"
RED = "#E85D75"
BLUE = "#4D90E8"
GREEN = "#55AD75"
ORANGE = "#F4A261"
YELLOW = "#FFD166"

root.configure(bg=BG)


def circle_enter(event, circle):
    canvas.itemconfigure(circle, fill=YELLOW)


def circle_leave(event, circle):
    canvas.itemconfigure(circle, fill=circle_colors[circle])


def move_rectangle(event):
    canvas.move(rectangle, 50, 40)


def triangle_click(event):
    print("Вы нажали на треугольник!")


title = tk.Label(
    root,
    text="Интерактивная сцена",
    font=("Arial", 20, "bold"),
    bg=BG,
    fg="#292A2C"
)
title.pack(pady=15)

canvas = tk.Canvas(
    root,
    width=600,
    height=400,
    bg=WHITE
)
canvas.pack(padx=20, pady=5)

circle1 = canvas.create_oval(
    50, 60, 110, 120,
    fill=RED,
    outline="black",
    tags=("circle", "circle1")
)

circle2 = canvas.create_oval(
    150, 180, 210, 240,
    fill=GREEN,
    outline="black",
    tags=("circle", "circle2")
)

circle_colors = {
    circle1: RED,
    circle2: GREEN
}

rectangle = canvas.create_rectangle(
    250, 70, 340, 140,
    fill=BLUE,
    outline="black",
    tags=("rectangle",)
)

rectangle2 = canvas.create_rectangle(
    400, 70, 480, 130,
    fill=ORANGE,
    outline="black",
    tags=("rectangle",)
)

triangle = canvas.create_polygon(
    300, 300,
    250, 200,
    350, 200,
    fill=YELLOW,
    outline="black",
    tags=("triangle",)
)

canvas.tag_bind(
    "circle1",
    "<Enter>",
    lambda event: circle_enter(event, circle1)
)

canvas.tag_bind(
    "circle1",
    "<Leave>",
    lambda event: circle_leave(event, circle1)
)

canvas.tag_bind(
    "circle2",
    "<Enter>",
    lambda event: circle_enter(event, circle2)
)

canvas.tag_bind(
    "circle2",
    "<Leave>",
    lambda event: circle_leave(event, circle2)
)

canvas.tag_bind(
    "rectangle",
    "<Button-1>",
    move_rectangle
)

canvas.tag_bind(
    "triangle",
    "<Button-1>",
    triangle_click
)

instruction = tk.Label(
    root,
    text="Наведите на круг или нажмите на фигуру",
    font=("Arial", 10),
    bg=BG,
    fg="#555555"
)
instruction.pack(pady=10)

root.mainloop()