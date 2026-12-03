import tkinter as tk
from tkinter import ttk, filedialog, messagebox

root = tk.Tk()
root.title("Текстовый редактор")
root.geometry("700x550")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"
RED = "#D9534F"

root.configure(bg=BG)


def open_file():
    file_path = filedialog.askopenfilename(
        title="Открыть текстовый файл",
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
            text="Файл успешно открыт",
            fg=GREEN
        )

    except (OSError, UnicodeError) as error:
        messagebox.showerror(
            "Ошибка",
            f"Не удалось открыть файл:\n{error}"
        )


def save_file():
    file_path = filedialog.asksaveasfilename(
        title="Сохранить текстовый файл",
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
            text="Файл успешно сохранён",
            fg=GREEN
        )

        messagebox.showinfo(
            "Сохранение",
            "Файл успешно сохранён!"
        )

    except (OSError, UnicodeError) as error:
        messagebox.showerror(
            "Ошибка",
            f"Не удалось сохранить файл:\n{error}"
        )


def clear_text():
    answer = messagebox.askyesno(
        "Очистка текста",
        "Вы действительно хотите очистить текст?"
    )

    if answer:
        text.delete("1.0", tk.END)

        status_label.config(
            text="Текст очищен",
            fg=RED
        )
    else:
        status_label.config(
            text="Очистка отменена",
            fg=TEXT
        )


title = tk.Label(
    root,
    text="Текстовый редактор",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)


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
    width=70,
    height=20,
    font=("Consolas", 12),
    wrap="word"
)
text.grid(
    row=0,
    column=0,
    sticky="nsew"
)


scrollbar = ttk.Scrollbar(
    text_frame,
    orient="vertical",
    command=text.yview
)
scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


text.config(
    yscrollcommand=scrollbar.set
)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=15)


open_button = tk.Button(
    buttons_frame,
    text="Открыть",
    command=open_file,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=25,
    pady=9,
    relief="flat",
    cursor="hand2"
)
open_button.grid(
    row=0,
    column=0,
    padx=7
)


save_button = tk.Button(
    buttons_frame,
    text="Сохранить",
    command=save_file,
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=25,
    pady=9,
    relief="flat",
    cursor="hand2"
)
save_button.grid(
    row=0,
    column=1,
    padx=7
)


clear_button = tk.Button(
    buttons_frame,
    text="Очистить",
    command=clear_text,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    padx=25,
    pady=9,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(
    row=0,
    column=2,
    padx=7
)


status_label = tk.Label(
    root,
    text="Готово к работе",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
status_label.pack(pady=(0, 10))


root.mainloop()