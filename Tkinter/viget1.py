import tkinter as tk

root = tk.Tk()
root.title("Мини-редактор с форматированием")
root.geometry("750x600")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


def make_bold():
    try:
        text.tag_add("bold", "sel.first", "sel.last")
    except tk.TclError:
        pass


def make_red():
    try:
        text.tag_add("red", "sel.first", "sel.last")
    except tk.TclError:
        pass


def make_green():
    try:
        text.tag_add("green", "sel.first", "sel.last")
    except tk.TclError:
        pass


def make_underline():
    try:
        text.tag_add("underline", "sel.first", "sel.last")
    except tk.TclError:
        pass


def remove_format():
    try:
        start = "sel.first"
        end = "sel.last"

        text.tag_remove("bold", start, end)
        text.tag_remove("red", start, end)
        text.tag_remove("green", start, end)
        text.tag_remove("underline", start, end)
        text.tag_remove("heading", start, end)
    except tk.TclError:
        pass


def clear_text():
    text.delete("1.0", tk.END)


def make_heading():
    try:
        text.tag_add("heading", "sel.first", "sel.last")
    except tk.TclError:
        pass


title = tk.Label(
    root,
    text="Мини-редактор с форматированием",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=20)

buttons_frame = tk.Frame(
    root,
    bg=BG
)
buttons_frame.pack(pady=10)

bold_button = tk.Button(
    buttons_frame,
    text="Жирный",
    command=make_bold,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
bold_button.grid(row=0, column=0, padx=4)

red_button = tk.Button(
    buttons_frame,
    text="Красный",
    command=make_red,
    font=("Arial", 10, "bold"),
    bg=RED,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
red_button.grid(row=0, column=1, padx=4)

green_button = tk.Button(
    buttons_frame,
    text="Зеленый",
    command=make_green,
    font=("Arial", 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
green_button.grid(row=0, column=2, padx=4)

underline_button = tk.Button(
    buttons_frame,
    text="Подчеркнуть",
    command=make_underline,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
underline_button.grid(row=0, column=3, padx=4)

remove_button = tk.Button(
    buttons_frame,
    text="Снять форматирование",
    command=remove_format,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
remove_button.grid(row=1, column=0, columnspan=2, padx=4, pady=8)

clear_button = tk.Button(
    buttons_frame,
    text="Очистить",
    command=clear_text,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(row=1, column=2, padx=4, pady=8)

heading_button = tk.Button(
    buttons_frame,
    text="Заголовок",
    command=make_heading,
    font=("Arial", 10, "bold"),
    bg=GREEN,
    fg=WHITE,
    padx=15,
    pady=7,
    relief="flat",
    cursor="hand2"
)
heading_button.grid(row=1, column=3, padx=4, pady=8)

text_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=15,
    pady=15
)
text_frame.pack(
    padx=30,
    pady=10,
    fill="both"
)

text = tk.Text(
    text_frame,
    width=65,
    height=20,
    font=("Arial", 12),
    wrap="word"
)
text.pack()

text.tag_configure(
    "bold",
    font=("Arial", 12, "bold")
)

text.tag_configure(
    "red",
    foreground=RED
)

text.tag_configure(
    "green",
    foreground=GREEN
)

text.tag_configure(
    "underline",
    underline=True
)

text.tag_configure(
    "heading",
    font=("Arial", 18, "bold"),
    lmargin1=20,
    lmargin2=20,
    spacing1=10,
    spacing3=10
)

root.mainloop()