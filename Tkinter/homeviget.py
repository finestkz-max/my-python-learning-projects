import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Мои заметки")
root.geometry("700x650")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)


def add_text():
    content = text.get("1.0", "end-1c").strip()

    if content:
        text.insert(tk.END, "\n")
    else:
        text.insert(tk.END, "Начните писать заметку...\n")

    text.mark_set("insert", tk.END)
    update_counters()


def show_note():
    title = title_entry.get().strip()
    content = text.get("1.0", "end-1c").strip()

    if not title:
        title = "Без названия"

    if not content:
        content = "Заметка пустая."

    result_label.config(
        text=f"Название: {title}\n\nСодержание:\n{content}"
    )


def clear_text():
    text.delete("1.0", tk.END)
    result_label.config(text="")
    update_counters()


def delete_last_line():
    last_line = int(text.index("end-1c").split(".")[0])

    if last_line <= 1:
        text.delete("1.0", "end")
    else:
        text.delete(f"{last_line}.0", "end")

    update_counters()


def update_counters(event=None):
    content = text.get("1.0", "end-1c")

    characters = len(content)

    if content:
        lines = len(content.splitlines())
    else:
        lines = 0

    count_label.config(
        text=f"Символов: {characters}    Строк: {lines}"
    )


title = tk.Label(
    root,
    text="Мои заметки",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)


main_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=25,
    pady=20
)
main_frame.pack(
    padx=30,
    fill="x"
)


title_label = tk.Label(
    main_frame,
    text="Название заметки:",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
title_label.grid(
    row=0,
    column=0,
    sticky="w",
    pady=(0, 10)
)


title_entry = tk.Entry(
    main_frame,
    font=("Arial", 12),
    width=40
)
title_entry.grid(
    row=0,
    column=1,
    padx=15,
    pady=(0, 10)
)


text_label = tk.Label(
    main_frame,
    text="Текст заметки:",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
text_label.grid(
    row=1,
    column=0,
    sticky="nw",
    pady=10
)


text_frame = tk.Frame(
    main_frame,
    bg=WHITE
)
text_frame.grid(
    row=1,
    column=1,
    padx=15
)


text = tk.Text(
    text_frame,
    width=45,
    height=15,
    font=("Arial", 12),
    wrap="word"
)
text.grid(
    row=0,
    column=0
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
buttons_frame.pack(pady=20)


add_button = tk.Button(
    buttons_frame,
    text="Добавить",
    command=add_text,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
add_button.grid(
    row=0,
    column=0,
    padx=5
)


clear_button = tk.Button(
    buttons_frame,
    text="Очистить",
    command=clear_text,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(
    row=0,
    column=1,
    padx=5
)


show_button = tk.Button(
    buttons_frame,
    text="Показать",
    command=show_note,
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
show_button.grid(
    row=0,
    column=2,
    padx=5
)


delete_button = tk.Button(
    buttons_frame,
    text="Удалить последнюю строку",
    command=delete_last_line,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)
delete_button.grid(
    row=1,
    column=0,
    columnspan=3,
    pady=10
)


count_label = tk.Label(
    root,
    text="Символов: 0    Строк: 0",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=PURPLE
)
count_label.pack(pady=5)


result_title = tk.Label(
    root,
    text="Результат",
    font=("Arial", 14, "bold"),
    bg=BG,
    fg=PURPLE
)
result_title.pack(pady=(10, 5))


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT,
    justify="left",
    anchor="w"
)
result_label.pack(
    padx=30,
    fill="x"
)


text.bind(
    "<KeyRelease>",
    update_counters
)

root.mainloop()