import tkinter as tk


# Рекурсивная функция обхода виджетов
def inspect_widget(widget, level=0):
    indent = "    " * level

    print(
        f"{indent}{widget.winfo_class()} "
        f"(width={widget.winfo_width()}, "
        f"height={widget.winfo_height()}, "
        f"x={widget.winfo_x()}, "
        f"y={widget.winfo_y()}, "
        f"parent={widget.master.winfo_class() if widget.master else None})"
    )

    # Ищем дочерние элементы
    for child in widget.winfo_children():
        inspect_widget(child, level + 1)


# Функция запуска инспектора
def get_information():
    # Обновляем окно перед получением информации
    root.update()

    print("\n===== ИНСПЕКТОР ИНТЕРФЕЙСА =====")
    inspect_widget(root)
    print("=================================\n")


# Главное окно
root = tk.Tk()

root.title("Инспектор интерфейса")
root.geometry("500x400")


# Первый Frame
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(pady=20)


# Label
label = tk.Label(
    frame,
    text="Введите имя:"
)
label.pack()


# Entry
entry = tk.Entry(frame)
entry.pack(pady=5)


# Button
button = tk.Button(
    frame,
    text="Кнопка"
)
button.pack(pady=5)


# Checkbutton
check_var = tk.BooleanVar()

checkbutton = tk.Checkbutton(
    root,
    text="Согласен",
    variable=check_var
)
checkbutton.pack(pady=10)


# Кнопка инспектора
inspect_button = tk.Button(
    root,
    text="Получить информацию",
    command=get_information
)
inspect_button.pack(pady=10)


root.mainloop()