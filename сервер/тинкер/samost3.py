import tkinter as tk
from tkinter import ttk

# Создаём главное окно
window = tk.Tk()
window.title("Исследование виджетов")
window.geometry("500x400")


# Функция для получения информации о виджете
def show_info(widget):
    print("-----------------------------")
    print("Виджет:", widget)
    print("Класс:", widget.winfo_class())
    print("Ширина:", widget.winfo_width())
    print("Высота:", widget.winfo_height())
    print("Координата X:", widget.winfo_x())
    print("Координата Y:", widget.winfo_y())
    print("Родитель:", widget.master)


# Создаём Frame
frame = ttk.Frame(window, padding=20)
frame.pack(pady=20)

# Создаём Label
label = ttk.Label(frame, text="Введите имя:")
label.pack()

# Создаём Entry
entry = ttk.Entry(frame)
entry.pack(pady=5)

# Создаём Checkbutton
checkbutton = ttk.Checkbutton(frame, text="Согласен")
checkbutton.pack(pady=5)

# Создаём Button
button = ttk.Button(frame, text="Проверить")
button.pack(pady=5)


# Обновляем окно, чтобы Tkinter рассчитал размеры
window.update()


# Информация о главном окне
print("===== ГЛАВНОЕ ОКНО =====")
show_info(window)

# Получаем вложенные элементы
print("\n===== ДОЧЕРНИЕ ВИДЖЕТЫ ОКНА =====")

for widget in window.winfo_children():
    show_info(widget)

    # Ищем вложенные виджеты внутри Frame
    children = widget.winfo_children()

    for child in children:
        show_info(child)


# Запускаем приложение
window.mainloop()