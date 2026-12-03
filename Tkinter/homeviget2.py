import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.title("Mini Word")
root.geometry("900x700")


BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
BLUE = "#377DFF"
GREEN = "#4CAF50"

root.configure(bg=BG)


def add_text():
    text.insert(
        tk.END,
        "Это мой документ Mini Word.\n"
        "Я изучаю работу с Text в Tkinter.\n"
    )


def get_text():
    content = text.get("1.0", "end-1c")

    if content:
        result_label.config(
            text=f"Полученный текст:\n{content}"
        )
    else:
        result_label.config(
            text="Документ пуст."
        )


def delete_text():
    try:
        text.delete("sel.first", "sel.last")
        result_label.config(text="Выделенный текст удалён.")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def replace_text():
    try:
        text.replace(
            "sel.first",
            "sel.last",
            "Заменённый текст"
        )
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def clear_text():
    text.delete("1.0", tk.END)
    result_label.config(text="")
    update_counters()


def undo_text():
    try:
        text.edit_undo()
    except tk.TclError:
        pass


def redo_text():
    try:
        text.edit_redo()
    except tk.TclError:
        pass


def make_bold():
    try:
        text.tag_add("bold", "sel.first", "sel.last")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def make_italic():
    try:
        text.tag_add("italic", "sel.first", "sel.last")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def make_underline():
    try:
        text.tag_add("underline", "sel.first", "sel.last")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def make_red():
    try:
        text.tag_add("red", "sel.first", "sel.last")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def make_blue():
    try:
        text.tag_add("blue", "sel.first", "sel.last")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def make_18px():
    try:
        text.tag_add("size18", "sel.first", "sel.last")
    except tk.TclError:
        result_label.config(text="Сначала выделите текст.")


def show_selected():
    try:
        selected = text.get("sel.first", "sel.last")

        result_label.config(
            text=f"Выделено:\n{selected}"
        )
    except tk.TclError:
        result_label.config(
            text="Сначала выделите текст."
        )


def update_counters(event=None):
    content = text.get("1.0", "end-1c")

    characters = len(content)

    if content:
        lines = len(content.splitlines())
    else:
        lines = 0

    count_label.config(
        text=f"Строк: {lines}    Символов: {characters}"
    )


def remove_format():
    try:
        start = "sel.first"
        end = "sel.last"

        text.tag_remove("bold", start, end)
        text.tag_remove("italic", start, end)
        text.tag_remove("underline", start, end)
        text.tag_remove("red", start, end)
        text.tag_remove("blue", start, end)
        text.tag_remove("size18", start, end)

        result_label.config(
            text="Форматирование снято."
        )
    except tk.TclError:
        result_label.config(
            text="Сначала выделите текст."
        )


title = tk.Label(
    root,
    text="Mini Word",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=15)


text_buttons = tk.Frame(
    root,
    bg=BG
)
text_buttons.pack(pady=5)


add_button = tk.Button(
    text_buttons,
    text="Добавить",
    command=add_text,
    bg=PURPLE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
add_button.grid(row=0, column=0, padx=4)


get_button = tk.Button(
    text_buttons,
    text="Получить",
    command=get_text,
    bg=PURPLE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
get_button.grid(row=0, column=1, padx=4)


delete_button = tk.Button(
    text_buttons,
    text="Удалить",
    command=delete_text,
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
delete_button.grid(row=0, column=2, padx=4)


replace_button = tk.Button(
    text_buttons,
    text="Заменить",
    command=replace_text,
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
replace_button.grid(row=0, column=3, padx=4)


clear_button = tk.Button(
    text_buttons,
    text="Очистить",
    command=clear_text,
    bg=RED,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
clear_button.grid(row=0, column=4, padx=4)


edit_buttons = tk.Frame(
    root,
    bg=BG
)
edit_buttons.pack(pady=8)


undo_button = tk.Button(
    edit_buttons,
    text="Undo",
    command=undo_text,
    bg=WHITE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
undo_button.grid(row=0, column=0, padx=4)


redo_button = tk.Button(
    edit_buttons,
    text="Redo",
    command=redo_text,
    bg=WHITE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
redo_button.grid(row=0, column=1, padx=4)


bold_button = tk.Button(
    edit_buttons,
    text="B",
    command=make_bold,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
bold_button.grid(row=0, column=2, padx=4)


italic_button = tk.Button(
    edit_buttons,
    text="I",
    command=make_italic,
    font=("Arial", 10, "italic"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
italic_button.grid(row=0, column=3, padx=4)


underline_button = tk.Button(
    edit_buttons,
    text="U",
    command=make_underline,
    font=("Arial", 10, "underline"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
underline_button.grid(row=0, column=4, padx=4)


red_button = tk.Button(
    edit_buttons,
    text="Red",
    command=make_red,
    bg=RED,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
red_button.grid(row=0, column=5, padx=4)


blue_button = tk.Button(
    edit_buttons,
    text="Blue",
    command=make_blue,
    bg=BLUE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
blue_button.grid(row=0, column=6, padx=4)


size_button = tk.Button(
    edit_buttons,
    text="18px",
    command=make_18px,
    bg=PURPLE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
size_button.grid(row=0, column=7, padx=4)


format_button = tk.Button(
    edit_buttons,
    text="Снять формат",
    command=remove_format,
    bg=WHITE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat"
)
format_button.grid(row=0, column=8, padx=4)


text_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
text_frame.pack(
    padx=30,
    pady=10
)


text = tk.Text(
    text_frame,
    width=85,
    height=23,
    font=("Arial", 12),
    wrap="word",
    undo=True
)
text.grid(row=0, column=0)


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


text.tag_configure(
    "bold",
    font=("Arial", 12, "bold")
)


text.tag_configure(
    "italic",
    font=("Arial", 12, "italic")
)


text.tag_configure(
    "underline",
    underline=True
)


text.tag_configure(
    "red",
    foreground=RED
)


text.tag_configure(
    "blue",
    foreground=BLUE
)


text.tag_configure(
    "size18",
    font=("Arial", 18)
)


bottom_frame = tk.Frame(
    root,
    bg=BG
)
bottom_frame.pack(
    padx=30,
    fill="x"
)


count_label = tk.Label(
    bottom_frame,
    text="Строк: 0    Символов: 0",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=PURPLE
)
count_label.pack(
    side="left"
)


selected_button = tk.Button(
    bottom_frame,
    text="Показать выделенное",
    command=show_selected,
    bg=GREEN,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat"
)
selected_button.pack(
    side="right"
)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    bg=BG,
    fg=TEXT,
    justify="left",
    anchor="w"
)
result_label.pack(
    padx=30,
    pady=8,
    fill="x"
)


text.bind(
    "<KeyRelease>",
    update_counters
)


root.mainloop()