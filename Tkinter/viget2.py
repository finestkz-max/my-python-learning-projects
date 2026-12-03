import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Mini Word")
root.geometry("800x650")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)


def add_text():
    text.insert(
        tk.END,
        "Это мой текстовый редактор Mini Word!\n"
        "Здесь я изучаю Tkinter и работу с текстом.\n"
    )
    update_count()


def get_text():
    content = text.get("1.0", tk.END).strip()

    if content:
        result_label.config(
            text=f"Полученный текст:\n{content}"
        )
    else:
        result_label.config(
            text="Текстовое поле пустое."
        )


def clear_text():
    text.delete("1.0", tk.END)
    result_label.config(text="")
    update_count()


def make_bold():
    try:
        text.tag_add("bold", "sel.first", "sel.last")
    except tk.TclError:
        pass


def make_italic():
    try:
        text.tag_add("italic", "sel.first", "sel.last")
    except tk.TclError:
        pass


def make_red():
    try:
        text.tag_add("red", "sel.first", "sel.last")
    except tk.TclError:
        pass


def make_underline():
    try:
        text.tag_add("underline", "sel.first", "sel.last")
    except tk.TclError:
        pass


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


def update_count(event=None):
    content = text.get("1.0", "end-1c")
    count_label.config(
        text=f"Символов: {len(content)}"
    )


def insert_image():
    image = tk.PhotoImage(width=120, height=80)

    for x in range(120):
        for y in range(80):
            if 10 < x < 110 and 10 < y < 70:
                image.put("#6C4AB6", (x, y))

    text.image_reference = image

    text.image_create(
        tk.INSERT,
        image=image
    )

    update_count()


def open_new():
    clear_text()
    text.edit_reset()
    result_label.config(
        text="Создан новый документ."
    )


def about():
    about_window = tk.Toplevel(root)
    about_window.title("О программе")
    about_window.geometry("350x220")
    about_window.resizable(False, False)
    about_window.configure(bg=BG)

    tk.Label(
        about_window,
        text="Mini Word",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=PURPLE
    ).pack(pady=20)

    tk.Label(
        about_window,
        text="Мини-текстовый редактор\n"
             "Версия: 1.0\n"
             "Разработчик: Aizhan",
        font=("Arial", 11),
        bg=BG,
        fg=TEXT,
        justify="center"
    ).pack()

    tk.Button(
        about_window,
        text="Закрыть",
        command=about_window.destroy,
        bg=PURPLE,
        fg=WHITE,
        padx=25,
        pady=8,
        relief="flat"
    ).pack(pady=20)


title = tk.Label(
    root,
    text="Mini Word",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=15)


toolbar = tk.Frame(
    root,
    bg=BG
)
toolbar.pack(pady=5)


bold_button = tk.Button(
    toolbar,
    text="Жирный",
    command=make_bold,
    font=("Arial", 10, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=12,
    pady=6,
    relief="flat"
)
bold_button.grid(row=0, column=0, padx=3)

italic_button = tk.Button(
    toolbar,
    text="Курсив",
    command=make_italic,
    font=("Arial", 10, "italic"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=12,
    pady=6,
    relief="flat"
)
italic_button.grid(row=0, column=1, padx=3)

red_button = tk.Button(
    toolbar,
    text="Красный",
    command=make_red,
    font=("Arial", 10, "bold"),
    bg=RED,
    fg=WHITE,
    padx=12,
    pady=6,
    relief="flat"
)
red_button.grid(row=0, column=2, padx=3)

underline_button = tk.Button(
    toolbar,
    text="Подчеркнуть",
    command=make_underline,
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    padx=12,
    pady=6,
    relief="flat"
)
underline_button.grid(row=0, column=3, padx=3)

undo_button = tk.Button(
    toolbar,
    text="Отменить",
    command=text_edit_undo if False else lambda: undo_text(),
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT,
    padx=12,
    pady=6,
    relief="flat"
)
undo_button.grid(row=1, column=0, padx=3, pady=6)

redo_button = tk.Button(
    toolbar,
    text="Повторить",
    command=lambda: redo_text(),
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT,
    padx=12,
    pady=6,
    relief="flat"
)
redo_button.grid(row=1, column=1, padx=3, pady=6)

clear_button = tk.Button(
    toolbar,
    text="Очистить",
    command=clear_text,
    font=("Arial", 10),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    padx=12,
    pady=6,
    relief="flat"
)
clear_button.grid(row=1, column=2, padx=3, pady=6)

add_button = tk.Button(
    toolbar,
    text="Добавить текст",
    command=add_text,
    font=("Arial", 10),
    bg=PURPLE,
    fg=WHITE,
    padx=12,
    pady=6,
    relief="flat"
)
add_button.grid(row=1, column=3, padx=3, pady=6)

get_button = tk.Button(
    toolbar,
    text="Получить текст",
    command=get_text,
    font=("Arial", 10),
    bg=PURPLE,
    fg=WHITE,
    padx=12,
    pady=6,
    relief="flat"
)
get_button.grid(row=2, column=0, padx=3, pady=6)

selected_button = tk.Button(
    toolbar,
    text="Показать выделенное",
    command=show_selected,
    font=("Arial", 10),
    bg=GREEN,
    fg=WHITE,
    padx=12,
    pady=6,
    relief="flat"
)
selected_button.grid(row=2, column=1, padx=3, pady=6)

image_button = tk.Button(
    toolbar,
    text="Вставить изображение",
    command=insert_image,
    font=("Arial", 10),
    bg=GREEN,
    fg=WHITE,
    padx=12,
    pady=6,
    relief="flat"
)
image_button.grid(row=2, column=2, columnspan=2, padx=3, pady=6)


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
    width=70,
    height=18,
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
    "red",
    foreground=RED
)

text.tag_configure(
    "underline",
    underline=True
)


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


text.bind(
    "<KeyRelease>",
    update_count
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
    text="Символов: 0",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=PURPLE
)
count_label.pack(side="left")

result_label = tk.Label(
    bottom_frame,
    text="",
    font=("Arial", 10),
    bg=BG,
    fg=TEXT,
    justify="left",
    anchor="w"
)
result_label.pack(
    side="left",
    padx=30
)


menu_bar = tk.Menu(root)

file_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

file_menu.add_command(
    label="Новый документ",
    command=open_new
)

file_menu.add_separator()

file_menu.add_command(
    label="Выход",
    command=root.destroy
)

help_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

help_menu.add_command(
    label="О программе",
    command=about
)

menu_bar.add_cascade(
    label="Файл",
    menu=file_menu
)

menu_bar.add_cascade(
    label="Помощь",
    menu=help_menu
)

root.config(
    menu=menu_bar
)

root.mainloop()