import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Редактор фигур")
root.geometry("850x680")
root.resizable(False, False)

BG = "#F2EFE8"
WHITE = "#FFFFFF"
TEXT = "#292A2C"
GOLD = "#A98549"
BORDER = "#DDD5C7"
RED = "#E85D75"
BLUE = "#4D90E8"
GREEN = "#55AD75"
GRAY = "#77736C"

root.configure(bg=BG)

selected_id = None
shapes = {}
deleted_shapes = []

color_var = tk.StringVar(value="")


def create_shape(shape_type, coords, fill):
    if shape_type == "Круг":
        item_id = canvas.create_oval(
            *coords,
            fill=fill,
            outline=BORDER,
            width=3,
            tags=("figure",)
        )
    elif shape_type == "Прямоугольник":
        item_id = canvas.create_rectangle(
            *coords,
            fill=fill,
            outline=BORDER,
            width=3,
            tags=("figure",)
        )
    else:
        item_id = canvas.create_polygon(
            *coords,
            fill=fill,
            outline=BORDER,
            width=3,
            tags=("figure",)
        )

    shapes[item_id] = {
        "type": shape_type,
        "fill": fill,
        "outline": BORDER,
        "width": 3
    }

    canvas.tag_bind(
        item_id,
        "<Button-1>",
        lambda event, current_id=item_id: select_shape(current_id)
    )

    return item_id


def update_coordinates():
    if selected_id is None or selected_id not in shapes:
        coordinates_label.config(text="Координаты: —")
        return

    coords = canvas.coords(selected_id)
    coords_text = ", ".join(str(round(value)) for value in coords)

    coordinates_label.config(
        text=f"Координаты: {coords_text}"
    )


def select_shape(item_id):
    global selected_id

    if selected_id is not None and selected_id in shapes:
        old_shape = shapes[selected_id]

        canvas.itemconfigure(
            selected_id,
            outline=old_shape["outline"],
            width=old_shape["width"]
        )

    selected_id = item_id
    shape = shapes[selected_id]

    canvas.itemconfigure(
        selected_id,
        outline=GOLD,
        width=5
    )

    if color_var.get():
        canvas.itemconfigure(
            selected_id,
            fill=color_var.get()
        )
        shape["fill"] = color_var.get()

    status_label.config(
        text=f"Выбрана фигура: {shape['type']}"
    )

    update_coordinates()


def change_color():
    if selected_id is None or selected_id not in shapes:
        status_label.config(
            text="Сначала выберите фигуру на холсте."
        )
        return

    new_color = color_var.get()

    canvas.itemconfigure(
        selected_id,
        fill=new_color
    )

    shapes[selected_id]["fill"] = new_color

    status_label.config(
        text="Цвет фигуры изменён."
    )


def scale_shape(factor):
    if selected_id is None or selected_id not in shapes:
        messagebox.showwarning(
            "Редактор фигур",
            "Сначала выберите фигуру."
        )
        return

    coords = canvas.coords(selected_id)

    x_values = coords[0::2]
    y_values = coords[1::2]

    center_x = (min(x_values) + max(x_values)) / 2
    center_y = (min(y_values) + max(y_values)) / 2

    new_coords = []

    for index, value in enumerate(coords):
        if index % 2 == 0:
            new_value = center_x + (value - center_x) * factor
        else:
            new_value = center_y + (value - center_y) * factor

        new_coords.append(new_value)

    canvas.coords(selected_id, *new_coords)

    update_coordinates()


def increase_shape():
    scale_shape(1.2)


def move_right():
    if selected_id is None or selected_id not in shapes:
        messagebox.showwarning(
            "Редактор фигур",
            "Сначала выберите фигуру."
        )
        return

    coords = canvas.coords(selected_id)

    for index in range(0, len(coords), 2):
        coords[index] += 20

    canvas.coords(selected_id, *coords)

    update_coordinates()

    status_label.config(
        text="Фигура перемещена вправо."
    )


def delete_shape():
    global selected_id

    if selected_id is None or selected_id not in shapes:
        messagebox.showwarning(
            "Удаление",
            "Сначала выберите фигуру."
        )
        return

    shape = shapes[selected_id]

    deleted_shapes.append({
        "type": shape["type"],
        "coords": canvas.coords(selected_id),
        "fill": shape["fill"],
        "outline": shape["outline"],
        "width": shape["width"]
    })

    canvas.delete(selected_id)
    del shapes[selected_id]

    selected_id = None

    coordinates_label.config(text="Координаты: —")
    status_label.config(text="Фигура удалена.")


def restore_shape():
    if not deleted_shapes:
        messagebox.showinfo(
            "Восстановление",
            "Нет удалённых фигур для восстановления."
        )
        return

    shape = deleted_shapes.pop()

    item_id = create_shape(
        shape["type"],
        shape["coords"],
        shape["fill"]
    )

    shapes[item_id]["outline"] = shape["outline"]
    shapes[item_id]["width"] = shape["width"]

    select_shape(item_id)

    status_label.config(
        text="Фигура восстановлена."
    )


title = tk.Label(
    root,
    text="Редактор фигур",
    font=("Georgia", 25, "bold"),
    bg=BG,
    fg=TEXT
)
title.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="Выберите фигуру и измените её",
    font=("Segoe UI", 11),
    bg=BG,
    fg=GRAY
)
subtitle.pack(pady=(0, 15))

canvas_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=10,
    pady=10,
    highlightbackground=BORDER,
    highlightthickness=1
)
canvas_frame.pack(padx=30)

canvas = tk.Canvas(
    canvas_frame,
    width=760,
    height=360,
    bg=WHITE,
    highlightthickness=0
)
canvas.pack()

canvas.create_text(
    380,
    25,
    text="MY SHAPES",
    font=("Segoe UI", 10, "bold"),
    fill=GRAY
)

create_shape(
    "Круг",
    [90, 100, 190, 200],
    RED
)

create_shape(
    "Прямоугольник",
    [310, 105, 440, 205],
    BLUE
)

create_shape(
    "Треугольник",
    [560, 205, 625, 80, 690, 205],
    GREEN
)

color_frame = tk.Frame(
    root,
    bg=BG
)
color_frame.pack(pady=(15, 8))

color_title = tk.Label(
    color_frame,
    text="Цвет фигуры:",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=TEXT
)
color_title.pack(side="left", padx=8)

colors = [
    ("Красный", RED),
    ("Синий", BLUE),
    ("Зелёный", GREEN)
]

for name, color in colors:
    radio = tk.Radiobutton(
        color_frame,
        text=name,
        variable=color_var,
        value=color,
        command=change_color,
        font=("Segoe UI", 10),
        bg=BG,
        fg=TEXT,
        selectcolor=WHITE,
        activebackground=BG,
        cursor="hand2"
    )
    radio.pack(side="left", padx=5)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=8)

increase_button = tk.Button(
    buttons_frame,
    text="Увеличить",
    command=increase_shape,
    font=("Segoe UI", 10, "bold"),
    bg=GOLD,
    fg=WHITE,
    padx=18,
    pady=9,
    relief="flat",
    cursor="hand2"
)
increase_button.grid(row=0, column=0, padx=5)

move_button = tk.Button(
    buttons_frame,
    text="Сдвинуть вправо",
    command=move_right,
    font=("Segoe UI", 10, "bold"),
    bg=WHITE,
    fg=TEXT,
    padx=18,
    pady=9,
    relief="flat",
    cursor="hand2"
)
move_button.grid(row=0, column=1, padx=5)

delete_button = tk.Button(
    buttons_frame,
    text="Удалить",
    command=delete_shape,
    font=("Segoe UI", 10, "bold"),
    bg="#8E4248",
    fg=WHITE,
    padx=18,
    pady=9,
    relief="flat",
    cursor="hand2"
)
delete_button.grid(row=0, column=2, padx=5)

restore_button = tk.Button(
    buttons_frame,
    text="Восстановить",
    command=restore_shape,
    font=("Segoe UI", 10, "bold"),
    bg=WHITE,
    fg=TEXT,
    padx=18,
    pady=9,
    relief="flat",
    cursor="hand2"
)
restore_button.grid(row=0, column=3, padx=5)

coordinates_label = tk.Label(
    root,
    text="Координаты: —",
    font=("Consolas", 10),
    bg=BG,
    fg=GRAY
)
coordinates_label.pack(pady=(10, 4))

status_label = tk.Label(
    root,
    text="Нажмите на фигуру, чтобы выбрать её.",
    font=("Segoe UI", 10),
    bg=BG,
    fg=TEXT
)
status_label.pack(pady=5)

root.mainloop()