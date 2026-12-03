
import tkinter as tk

root = tk.Tk()
root.title("Мой дом")
root.geometry("740x510")
root.resizable(False, False)

# Создаем холст
canvas = tk.Canvas(
    root,
    width=700,
    height=420,
    bg="#AEE3F8"
)
canvas.pack(pady=10)

# Название рисунка
canvas.create_text(
    350, 25,
    text="Мой дом",
    font=("Arial", 20, "bold"),
    fill="#24445C"
)

# Солнце
canvas.create_oval(
    570, 55, 630, 115,
    fill="#FFD700",
    outline="#F5A623",
    width=2,
    tags=("sun",)
)

# Лучи солнца
canvas.create_line(600, 42, 600, 25, fill="#F5A623", width=3)
canvas.create_line(600, 125, 600, 140, fill="#F5A623", width=3)
canvas.create_line(557, 85, 540, 85, fill="#F5A623", width=3)
canvas.create_line(643, 85, 660, 85, fill="#F5A623", width=3)
canvas.create_line(570, 55, 558, 43, fill="#F5A623", width=3)
canvas.create_line(630, 55, 642, 43, fill="#F5A623", width=3)
canvas.create_line(570, 115, 558, 127, fill="#F5A623", width=3)
canvas.create_line(630, 115, 642, 127, fill="#F5A623", width=3)

# Облако слева
canvas.create_oval(50, 65, 100, 100, fill="white", outline="white", tags=("clouds",))
canvas.create_oval(75, 45, 125, 100, fill="white", outline="white", tags=("clouds",))
canvas.create_oval(105, 65, 155, 100, fill="white", outline="white", tags=("clouds",))

# Облако справа
canvas.create_oval(430, 65, 475, 95, fill="white", outline="white", tags=("clouds",))
canvas.create_oval(450, 45, 500, 95, fill="white", outline="white", tags=("clouds",))
canvas.create_oval(480, 65, 525, 95, fill="white", outline="white", tags=("clouds",))

# Земля
canvas.create_rectangle(
    0, 320, 700, 420,
    fill="#72BF6A",
    outline="#72BF6A",
    tags=("ground",)
)

# Дерево: ствол
canvas.create_rectangle(
    115, 240, 145, 335,
    fill="#8B5A2B",
    outline="#654321",
    tags=("tree",)
)

# Дерево: крона
canvas.create_oval(
    70, 180, 145, 260,
    fill="#27834A",
    outline="#206B3B",
    tags=("tree",)
)
canvas.create_oval(
    105, 155, 180, 245,
    fill="#36A65C",
    outline="#206B3B",
    tags=("tree",)
)
canvas.create_oval(
    135, 190, 200, 260,
    fill="#27834A",
    outline="#206B3B",
    tags=("tree",)
)

# Дорожка
canvas.create_polygon(
    350, 335,
    390, 335,
    460, 420,
    285, 420,
    fill="#C9C9C9",
    outline="#A0A0A0",
    tags=("path",)
)

# Основание дома
canvas.create_rectangle(
    245, 180, 500, 340,
    fill="#F4D3A1",
    outline="#8B5A2B",
    width=3,
    tags=("house",)
)

# Крыша
canvas.create_polygon(
    215, 190,
    372, 95,
    530, 190,
    fill="#D95757",
    outline="#8B3030",
    width=3,
    tags=("house", "roof")
)

# Первое окно
canvas.create_rectangle(
    275, 220, 330, 270,
    fill="#BDEBFF",
    outline="#6B4A2D",
    width=3,
    tags=("house", "window")
)

# Перекладины первого окна
canvas.create_line(302, 220, 302, 270, fill="#6B4A2D", width=2, tags=("house", "window"))
canvas.create_line(275, 245, 330, 245, fill="#6B4A2D", width=2, tags=("house", "window"))

# Второе окно
canvas.create_rectangle(
    415, 220, 470, 270,
    fill="#BDEBFF",
    outline="#6B4A2D",
    width=3,
    tags=("house", "window")
)

# Перекладины второго окна
canvas.create_line(442, 220, 442, 270, fill="#6B4A2D", width=2, tags=("house", "window"))
canvas.create_line(415, 245, 470, 245, fill="#6B4A2D", width=2, tags=("house", "window"))

# Дверь
canvas.create_rectangle(
    350, 265, 395, 340,
    fill="#9B623B",
    outline="#654321",
    width=3,
    tags=("house", "door")
)

# Ручка двери
canvas.create_oval(
    383, 300, 389, 306,
    fill="#FFD700",
    outline="#B8860B",
    tags=("house", "door")
)

# Цвета для крыши
roof_colors = ["#D95757", "#4D79D8", "#6B9E54", "#9B69C6"]
roof_color_index = 0


# Функция смены цвета крыши
def change_roof_color():
    global roof_color_index

    roof_color_index = roof_color_index + 1

    if roof_color_index == len(roof_colors):
        roof_color_index = 0

    canvas.itemconfigure(
        "roof",
        fill=roof_colors[roof_color_index]
    )


# Функция удаления облаков
def delete_clouds():
    canvas.delete("clouds")


# Кнопки
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

roof_button = tk.Button(
    button_frame,
    text="Сменить цвет крыши",
    command=change_roof_color
)
roof_button.pack(side="left", padx=10)

cloud_button = tk.Button(
    button_frame,
    text="Удалить облака",
    command=delete_clouds
)
cloud_button.pack(side="left", padx=10)

root.mainloop()
