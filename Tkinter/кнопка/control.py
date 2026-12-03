import tkinter as tk


# Функция изменения статуса
def turn_on():
    status_label.config(
        text="Статус: Система включена"
    )


def turn_off():
    status_label.config(
        text="Статус: Система выключена"
    )


def restart():
    status_label.config(
        text="Статус: Перезагрузка..."
    )

    root.after(
        1500,
        turn_on
    )


# Закрытие
def exit_app(event=None):
    root.destroy()


# Создаём окно
root = tk.Tk()
root.title("Панель управления")
root.geometry("400x300")
root.resizable(False, False)


# Заголовок
title_label = tk.Label(
    root,
    text="ПАНЕЛЬ УПРАВЛЕНИЯ",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=20)


# Кнопка включения
on_button = tk.Button(
    root,
    text="Включить",
    width=15,
    command=turn_on
)
on_button.pack(pady=5)


# Кнопка выключения
off_button = tk.Button(
    root,
    text="Выключить",
    width=15,
    command=turn_off
)
off_button.pack(pady=5)


# Статус
status_label = tk.Label(
    root,
    text="Статус: Система выключена",
    font=("Arial", 12)
)
status_label.pack(pady=15)


# Перезагрузка
restart_button = tk.Button(
    root,
    text="Перезагрузка",
    width=15,
    command=restart
)
restart_button.pack(pady=5)


# Горячие клавиши
root.bind("<Control-e>", lambda event: turn_on())
root.bind("<Control-d>", lambda event: turn_off())
root.bind("<Control-r>", lambda event: restart())

# Escape закрывает программу
root.bind("<Escape>", exit_app)


root.mainloop()