import tkinter as tk
from tkinter import ttk, filedialog, messagebox

root = tk.Tk()
root.title("Менеджер заметок")
root.geometry("800x600")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"
RED = "#D9534F"

root.configure(bg=BG)


def new_note():
    answer = messagebox.askyesno(
        "Новая заметка",
        "Очистить текущую заметку и создать новую?"
    )

    if answer:
        text.delete("1.0", tk.END)

        status_label.config(
            text="Создана новая заметка",
            fg=GREEN
        )

        messagebox.showinfo(
            "Новая заметка",
            "Новая заметка готова!"
        )


def open_note():
    file_path = filedialog.askopenfilename(
        title="Открыть заметку",
        filetypes=[
            ("Текстовые файлы", "*.txt"),
            ("Все файлы", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        text.delete("1.0", tk.END)
        text.insert("1.0", content)

        status_label.config(
            text=f"Открыт файл: {file_path.split('/')[-1]}",
            fg=GREEN
        )

        messagebox.showinfo(
            "Открытие",
            "Заметка успешно открыта!"
        )

    except (OSError, UnicodeError) as error:
        messagebox.showerror(
            "Ошибка открытия",
            f"Не удалось открыть файл:\n{error}"
        )


def open_multiple_notes():
    file_paths = filedialog.askopenfilenames(
        title="Выбрать несколько заметок",
        filetypes=[
            ("Текстовые файлы", "*.txt"),
            ("Все файлы", "*.*")
        ]
    )

    if not file_paths:
        return

    files_window = tk.Toplevel(root)
    files_window.title("Выбранные файлы")
    files_window.geometry("650x350")
    files_window.configure(bg=BG)

    title_label = tk.Label(
        files_window,
        text="Список выбранных файлов",
        font=("Arial", 17, "bold"),
        bg=BG,
        fg=PURPLE
    )
    title_label.pack(pady=15)

    list_frame = tk.Frame(
        files_window,
        bg=WHITE,
        padx=10,
        pady=10
    )
    list_frame.pack(
        padx=20,
        pady=5,
        fill="both",
        expand=True
    )

    files_list = tk.Listbox(
        list_frame,
        font=("Arial", 10),
        width=80,
        height=12,
        selectmode=tk.SINGLE
    )
    files_list.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    scrollbar = ttk.Scrollbar(
        list_frame,
        orient="vertical",
        command=files_list.yview
    )
    scrollbar.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    files_list.config(
        yscrollcommand=scrollbar.set
    )

    for path in file_paths:
        files_list.insert(tk.END, path)

    count_label = tk.Label(
        files_window,
        text=f"Выбрано файлов: {len(file_paths)}",
        font=("Arial", 11, "bold"),
        bg=BG,
        fg=PURPLE
    )
    count_label.pack(pady=10)

    status_label.config(
        text=f"Выбрано файлов: {len(file_paths)}",
        fg=GREEN
    )


def save_note():
    file_path = filedialog.asksaveasfilename(
        title="Сохранить заметку",
        defaultextension=".txt",
        filetypes=[
            ("Текстовые файлы", "*.txt"),
            ("Все файлы", "*.*")
        ]
    )

    if not file_path:
        return

    content = text.get("1.0", "end-1c")

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        status_label.config(
            text="Заметка успешно сохранена",
            fg=GREEN
        )

        messagebox.showinfo(
            "Сохранение",
            "Заметка успешно сохранена!"
        )

    except (OSError, UnicodeError) as error:
        messagebox.showerror(
            "Ошибка сохранения",
            f"Не удалось сохранить заметку:\n{error}"
        )


title = tk.Label(
    root,
    text="Мои заметки",
    font=("Arial", 25, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)

description = tk.Label(
    root,
    text="Создавайте, открывайте и сохраняйте текстовые заметки",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
description.pack(pady=5)

text_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
text_frame.pack(
    padx=30,
    pady=10,
    fill="both",
    expand=True
)

text = tk.Text(
    text_frame,
    width=80,
    height=20,
    font=("Arial", 12),
    wrap="word",
    undo=True
)
text.grid(
    row=0,
    column=0,
    sticky="nsew"
)

text_scrollbar = ttk.Scrollbar(
    text_frame,
    orient="vertical",
    command=text.yview
)
text_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)

text.config(
    yscrollcommand=text_scrollbar.set
)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=12)

new_button = tk.Button(
    buttons_frame,
    text="Новая",
    command=new_note,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=16,
    pady=9,
    relief="flat",
    cursor="hand2"
)
new_button.grid(
    row=0,
    column=0,
    padx=4
)

open_button = tk.Button(
    buttons_frame,
    text="Открыть",
    command=open_note,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=16,
    pady=9,
    relief="flat",
    cursor="hand2"
)
open_button.grid(
    row=0,
    column=1,
    padx=4
)

multiple_button = tk.Button(
    buttons_frame,
    text="Открыть несколько",
    command=open_multiple_notes,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=16,
    pady=9,
    relief="flat",
    cursor="hand2"
)
multiple_button.grid(
    row=0,
    column=2,
    padx=4
)

save_button = tk.Button(
    buttons_frame,
    text="Сохранить",
    command=save_note,
    font=("Arial", 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=16,
    pady=9,
    relief="flat",
    cursor="hand2"
)
save_button.grid(
    row=0,
    column=3,
    padx=4
)

status_label = tk.Label(
    root,
    text="Готово к работе",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=TEXT
)
status_label.pack(pady=(0, 12))

root.mainloop()