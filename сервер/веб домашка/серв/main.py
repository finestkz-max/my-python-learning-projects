import tkinter as tk
from tkinter import filedialog, messagebox
import os
from openpyxl import load_workbook


def select_folder():
    folder = filedialog.askdirectory()

    if folder:
        folder_path.delete(0, tk.END)
        folder_path.insert(0, folder)


def analyze_excel():
    folder = folder_path.get()

    if not folder:
        messagebox.showwarning(
            "Внимание",
            "Выберите папку."
        )
        return

    if not os.path.exists(folder):
        messagebox.showerror(
            "Ошибка",
            "Папка не найдена."
        )
        return

    files = 0
    rows = 0

    for file in os.listdir(folder):

        if file.endswith(".xlsx"):

            path = os.path.join(folder, file)

            try:
                book = load_workbook(
                    path,
                    read_only=True
                )

                for sheet in book.worksheets:
                    rows += sheet.max_row

                book.close()

                files += 1

            except Exception:
                pass

    files_label.config(
        text=f"Excel-файлов найдено: {files}"
    )

    rows_label.config(
        text=f"Всего строк: {rows}"
    )

    status_label.config(
        text="✓ Анализ завершён"
    )


# Создаём окно
window = tk.Tk()

window.title("Анализатор Excel")
window.geometry("600x400")
window.resizable(False, False)


# Заголовок
title = tk.Label(
    window,
    text="📊 Анализатор Excel",
    font=("Arial", 24, "bold")
)

title.pack(pady=25)


# Описание
description = tk.Label(
    window,
    text="Выберите папку с Excel-файлами:",
    font=("Arial", 12)
)

description.pack()


# Поле папки
folder_frame = tk.Frame(window)

folder_frame.pack(pady=15)


folder_path = tk.Entry(
    folder_frame,
    width=45,
    font=("Arial", 11)
)

folder_path.pack(
    side=tk.LEFT,
    padx=5
)


# Кнопка обзора
browse_button = tk.Button(
    folder_frame,
    text="Обзор",
    command=select_folder,
    width=10
)

browse_button.pack(
    side=tk.LEFT
)


# Кнопка анализа
analyze_button = tk.Button(
    window,
    text="🔍 Начать анализ",
    command=analyze_excel,
    font=("Arial", 13, "bold"),
    padx=20,
    pady=8
)

analyze_button.pack(pady=15)


# Разделитель
separator = tk.Label(
    window,
    text="────────────────────────────",
    font=("Arial", 10)
)

separator.pack()


# Количество файлов
files_label = tk.Label(
    window,
    text="Excel-файлов найдено: 0",
    font=("Arial", 13)
)

files_label.pack(pady=10)


# Количество строк
rows_label = tk.Label(
    window,
    text="Всего строк: 0",
    font=("Arial", 16, "bold")
)

rows_label.pack(pady=5)


# Статус
status_label = tk.Label(
    window,
    text="",
    font=("Arial", 12)
)

status_label.pack(pady=15)


window.mainloop()