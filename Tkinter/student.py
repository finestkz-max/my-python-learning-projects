import tkinter as tk
from tkinter import messagebox


# Главное окно
root = tk.Tk()
root.title("Калькулятор оценки студента")
root.geometry("600x850")
root.resizable(False, False)


# Переменные
student_var = tk.StringVar()
practice_var = tk.StringVar()
control_var = tk.StringVar()
exam_var = tk.StringVar()

extra_lessons_var = tk.BooleanVar(value=False)
extra_task_var = tk.BooleanVar(value=False)

education_var = tk.StringVar(value="Очная")


# Заголовок
tk.Label(
    root,
    text="Калькулятор оценки студента",
    font=("Arial", 17, "bold")
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=20
)


# ФИО
tk.Label(
    root,
    text="ФИО студента:"
).grid(
    row=1,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

tk.Entry(
    root,
    textvariable=student_var,
    width=30
).grid(
    row=1,
    column=1,
    padx=20,
    pady=10
)


# Практические
tk.Label(
    root,
    text="Практические работы:"
).grid(
    row=2,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

tk.Entry(
    root,
    textvariable=practice_var,
    width=30
).grid(
    row=2,
    column=1,
    padx=20,
    pady=10
)


# Контрольная
tk.Label(
    root,
    text="Контрольная:"
).grid(
    row=3,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

tk.Entry(
    root,
    textvariable=control_var,
    width=30
).grid(
    row=3,
    column=1,
    padx=20,
    pady=10
)


# Экзамен
tk.Label(
    root,
    text="Экзамен:"
).grid(
    row=4,
    column=0,
    padx=20,
    pady=10,
    sticky="e"
)

tk.Entry(
    root,
    textvariable=exam_var,
    width=30
).grid(
    row=4,
    column=1,
    padx=20,
    pady=10
)


# Дополнительные баллы
tk.Checkbutton(
    root,
    text="Посещал дополнительные занятия (+5)",
    variable=extra_lessons_var
).grid(
    row=5,
    column=0,
    columnspan=2,
    pady=8
)

tk.Checkbutton(
    root,
    text="Выполнил дополнительное задание (+5)",
    variable=extra_task_var
).grid(
    row=6,
    column=0,
    columnspan=2,
    pady=8
)


# Форма обучения
tk.Label(
    root,
    text="Форма обучения:",
    font=("Arial", 11, "bold")
).grid(
    row=7,
    column=0,
    columnspan=2,
    pady=(15, 5)
)


tk.Radiobutton(
    root,
    text="Очная",
    variable=education_var,
    value="Очная"
).grid(row=8, column=0, columnspan=2)

tk.Radiobutton(
    root,
    text="Заочная",
    variable=education_var,
    value="Заочная"
).grid(row=9, column=0, columnspan=2)

tk.Radiobutton(
    root,
    text="Онлайн",
    variable=education_var,
    value="Онлайн"
).grid(row=10, column=0, columnspan=2)


# Функция расчёта
def calculate_grade():
    student = student_var.get().strip()

    try:
        practice = float(practice_var.get())
        control = float(control_var.get())
        exam = float(exam_var.get())

        # Проверяем диапазон
        if not (0 <= practice <= 100):
            raise ValueError

        if not (0 <= control <= 100):
            raise ValueError

        if not (0 <= exam <= 100):
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Оценки должны быть числами от 0 до 100."
        )
        return

    if not student:
        messagebox.showerror(
            "Ошибка",
            "Введите ФИО студента."
        )
        return

    # Основной расчёт
    total = (
        practice * 0.4
        + control * 0.2
        + exam * 0.4
    )

    # Дополнительные баллы
    if extra_lessons_var.get():
        total += 5

    if extra_task_var.get():
        total += 5

    # Не позволяем результату быть больше 100
    total = min(total, 100)

    # Определяем результат
    if total >= 90:
        result = "Отлично"
    elif total >= 75:
        result = "Хорошо"
    elif total >= 60:
        result = "Удовлетворительно"
    else:
        result = "Неудовлетворительно"

    # Вывод
    result_label.config(
        text=(
            f"Студент: {student}\n"
            f"Итоговый балл: {total:.0f}\n"
            f"Результат: {result}\n"
            f"Форма обучения: {education_var.get()}"
        )
    )


# Кнопка
tk.Button(
    root,
    text="Рассчитать",
    width=20,
    command=calculate_grade
).grid(
    row=11,
    column=0,
    columnspan=2,
    pady=20
)


# Результат
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    justify="left"
)
result_label.grid(
    row=12,
    column=0,
    columnspan=2,
    pady=10
)


root.mainloop()