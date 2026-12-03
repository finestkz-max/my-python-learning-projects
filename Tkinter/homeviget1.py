import tkinter as tk
from tkinter import ttk, filedialog
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import re


root = tk.Tk()
root.title("Редактор Python-кода")
root.geometry("850x750")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


def run_code():
    code = code_text.get("1.0", "end-1c")

    output = StringIO()

    try:
        with redirect_stdout(output), redirect_stderr(output):
            exec(code, {})
        result = output.getvalue()

        if not result:
            result = "Код выполнен успешно."

        result_text.delete("1.0", tk.END)
        result_text.insert("1.0", result)
        status_label.config(
            text="Код выполнен",
            fg=GREEN
        )

    except Exception as error:
        result_text.delete("1.0", tk.END)
        result_text.insert(
            "1.0",
            f"Ошибка:\n{error}"
        )
        status_label.config(
            text="Ошибка выполнения",
            fg=RED
        )

    highlight_code()


def clear_code():
    code_text.delete("1.0", tk.END)
    result_text.delete("1.0", tk.END)
    status_label.config(
        text="Код очищен",
        fg=TEXT
    )


def save_code():
    code = code_text.get("1.0", "end-1c")

    file_path = filedialog.asksaveasfilename(
        title="Сохранить Python-код",
        defaultextension=".py",
        filetypes=[
            ("Python files", "*.py"),
            ("All files", "*.*")
        ]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(code)

        status_label.config(
            text="Файл сохранён",
            fg=GREEN
        )


def undo_code():
    try:
        code_text.edit_undo()
    except tk.TclError:
        pass


def redo_code():
    try:
        code_text.edit_redo()
    except tk.TclError:
        pass


def highlight_code(event=None):
    code_text.tag_remove(
        "keyword",
        "1.0",
        tk.END
    )

    code_text.tag_remove(
        "print",
        "1.0",
        tk.END
    )

    code = code_text.get("1.0", "end-1c")

    pattern = r"\b(print|def|if|else|for|while|import)\b"

    for match in re.finditer(pattern, code):
        word = match.group()

        start = f"1.0 + {match.start()} chars"
        end = f"1.0 + {match.end()} chars"

        if word == "print":
            code_text.tag_add(
                "print",
                start,
                end
            )
        else:
            code_text.tag_add(
                "keyword",
                start,
                end
            )


title = tk.Label(
    root,
    text="Редактор Python-кода",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)


buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=5)


run_button = tk.Button(
    buttons_frame,
    text="Запустить",
    command=run_code,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
run_button.grid(row=0, column=0, padx=5)


clear_button = tk.Button(
    buttons_frame,
    text="Очистить",
    command=clear_code,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(row=0, column=1, padx=5)


save_button = tk.Button(
    buttons_frame,
    text="Сохранить",
    command=save_code,
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
save_button.grid(row=0, column=2, padx=5)


undo_button = tk.Button(
    buttons_frame,
    text="Отменить",
    command=undo_code,
    font=("Arial", 11),
    bg=WHITE,
    fg=TEXT,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
undo_button.grid(row=0, column=3, padx=5)


redo_button = tk.Button(
    buttons_frame,
    text="Повторить",
    command=redo_code,
    font=("Arial", 11),
    bg=WHITE,
    fg=TEXT,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
redo_button.grid(row=0, column=4, padx=5)


code_title = tk.Label(
    root,
    text="Код:",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=PURPLE
)
code_title.pack(
    anchor="w",
    padx=35,
    pady=(15, 5)
)


code_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
code_frame.pack(
    padx=30,
    fill="x"
)


code_text = tk.Text(
    code_frame,
    width=75,
    height=18,
    font=("Consolas", 12),
    undo=True,
    wrap="none"
)
code_text.grid(
    row=0,
    column=0
)


code_scrollbar = ttk.Scrollbar(
    code_frame,
    orient="vertical",
    command=code_text.yview
)
code_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


code_text.config(
    yscrollcommand=code_scrollbar.set
)


code_text.tag_configure(
    "keyword",
    foreground=PURPLE,
    font=("Consolas", 12, "bold")
)


code_text.tag_configure(
    "print",
    foreground=RED,
    font=("Consolas", 12, "bold")
)


result_title = tk.Label(
    root,
    text="Результат:",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=PURPLE
)
result_title.pack(
    anchor="w",
    padx=35,
    pady=(15, 5)
)


result_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
result_frame.pack(
    padx=30,
    fill="x"
)


result_text = tk.Text(
    result_frame,
    width=75,
    height=8,
    font=("Consolas", 11),
    wrap="word"
)
result_text.grid(
    row=0,
    column=0
)


result_scrollbar = ttk.Scrollbar(
    result_frame,
    orient="vertical",
    command=result_text.yview
)
result_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


result_text.config(
    yscrollcommand=result_scrollbar.set
)


status_label = tk.Label(
    root,
    text="Готово",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=TEXT
)
status_label.pack(pady=10)


code_text.bind(
    "<KeyRelease>",
    highlight_code
)


code_text.insert(
    "1.0",
    'print("Hello World")\n'
    'name = "Aizhan"\n'
    'print(name)\n'
)


highlight_code()

root.mainloop()