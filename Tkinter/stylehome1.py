import tkinter as tk
from tkinter import font


root = tk.Tk()
root.title("Моё приложение")
root.geometry("700x550")
root.resizable(False, False)


themes = {
    "light": {
        "bg": "#F2EFE8",
        "card": "#FFFFFF",
        "panel": "#F7F4ED",
        "text": "#292A2C",
        "muted": "#77736C",
        "accent": "#876A3E",
        "accent_hover": "#A38453",
        "button_text": "#FFFFFF",
        "entry_bg": "#FFFFFF",
        "entry_fg": "#292A2C",
        "border": "#DDD5C7",
        "status": "#54745D"
    },
    "dark": {
        "bg": "#111315",
        "card": "#1B1E22",
        "panel": "#24282D",
        "text": "#F3EFE6",
        "muted": "#A5A6A6",
        "accent": "#C6A66B",
        "accent_hover": "#E0C995",
        "button_text": "#171819",
        "entry_bg": "#292D32",
        "entry_fg": "#F3EFE6",
        "border": "#353940",
        "status": "#B9D6B5"
    }
}

current_theme = "dark"


def apply_theme(theme_name):
    global current_theme

    current_theme = theme_name
    colors = themes[theme_name]

    root.configure(bg=colors["bg"])

    header.configure(bg=colors["bg"])
    brand_label.configure(
        bg=colors["bg"],
        fg=colors["accent"]
    )

    card.configure(
        bg=colors["card"],
        highlightbackground=colors["border"]
    )

    title_label.configure(
        bg=colors["card"],
        fg=colors["text"]
    )

    description_label.configure(
        bg=colors["card"],
        fg=colors["muted"]
    )

    entry_title.configure(
        bg=colors["card"],
        fg=colors["text"]
    )

    name_entry.configure(
        bg=colors["entry_bg"],
        fg=colors["entry_fg"],
        insertbackground=colors["entry_fg"],
        highlightbackground=colors["border"],
        highlightcolor=colors["accent"]
    )

    theme_status.configure(
        bg=colors["panel"],
        fg=colors["status"]
    )

    current_theme_label.configure(
        bg=colors["card"],
        fg=colors["muted"],
        text=(
            "ТЕКУЩАЯ ТЕМА  /  "
            + ("СВЕТЛАЯ" if theme_name == "light" else "ТЁМНАЯ")
        )
    )

    for button in theme_buttons:
        button.configure(
            bg=colors["panel"],
            fg=colors["text"],
            activebackground=colors["border"],
            activeforeground=colors["text"]
        )

    toggle_button.configure(
        bg=colors["accent"],
        fg=colors["button_text"],
        activebackground=colors["accent_hover"],
        activeforeground=colors["button_text"]
    )

    footer.configure(
        bg=colors["bg"],
        fg=colors["muted"]
    )


def light_theme():
    apply_theme("light")


def dark_theme():
    apply_theme("dark")


def toggle_theme():
    if current_theme == "dark":
        light_theme()
    else:
        dark_theme()


def save_name():
    name = name_entry.get().strip()

    if name:
        theme_status.configure(
            text=f"Добро пожаловать, {name}!",
            fg=themes[current_theme]["status"]
        )
    else:
        theme_status.configure(
            text="Введите своё имя в поле выше."
        )


header = tk.Frame(
    root,
    bg="#111315"
)
header.pack(fill="x", pady=(25, 15))

brand_label = tk.Label(
    header,
    text="A T E L I E R   /   D I G I T A L",
    font=("Segoe UI", 10, "bold"),
    bg="#111315",
    fg="#C6A66B"
)
brand_label.pack()


card = tk.Frame(
    root,
    bg="#1B1E22",
    padx=35,
    pady=25,
    highlightthickness=1,
    highlightbackground="#353940"
)
card.pack(
    padx=55,
    pady=15,
    fill="both",
    expand=True
)


title_font = font.Font(
    root=root,
    family="Georgia",
    size=26,
    weight="bold"
)

title_label = tk.Label(
    card,
    text="Моё приложение",
    font=title_font,
    bg="#1B1E22",
    fg="#F3EFE6"
)
title_label.pack(pady=(5, 8))


description_label = tk.Label(
    card,
    text="Добро пожаловать!",
    font=("Segoe UI", 12),
    bg="#1B1E22",
    fg="#A5A6A6"
)
description_label.pack(pady=(0, 20))


entry_title = tk.Label(
    card,
    text="ВАШЕ ИМЯ",
    font=("Segoe UI", 9, "bold"),
    bg="#1B1E22",
    fg="#F3EFE6"
)
entry_title.pack(anchor="w", pady=(0, 7))


name_entry = tk.Entry(
    card,
    font=("Segoe UI", 12),
    relief="flat",
    bd=0,
    bg="#292D32",
    fg="#F3EFE6",
    insertbackground="#F3EFE6",
    highlightthickness=1,
    highlightbackground="#353940",
    highlightcolor="#C6A66B"
)
name_entry.pack(fill="x", ipady=10)


save_button = tk.Button(
    card,
    text="Сохранить имя",
    command=save_name,
    font=("Segoe UI", 10, "bold"),
    bg="#C6A66B",
    fg="#171819",
    activebackground="#E0C995",
    activeforeground="#171819",
    cursor="hand2",
    relief="flat",
    bd=0,
    pady=9
)
save_button.pack(fill="x", pady=(10, 20))


current_theme_label = tk.Label(
    card,
    text="ТЕКУЩАЯ ТЕМА  /  ТЁМНАЯ",
    font=("Segoe UI", 9, "bold"),
    bg="#1B1E22",
    fg="#A5A6A6"
)
current_theme_label.pack(pady=(0, 8))


theme_buttons_frame = tk.Frame(
    card,
    bg="#1B1E22"
)
theme_buttons_frame.pack(fill="x")


light_button = tk.Button(
    theme_buttons_frame,
    text="Светлая тема",
    command=light_theme,
    font=("Segoe UI", 10, "bold"),
    cursor="hand2",
    relief="flat",
    bd=0,
    pady=10
)
light_button.pack(
    side="left",
    expand=True,
    fill="x",
    padx=(0, 5)
)


dark_button = tk.Button(
    theme_buttons_frame,
    text="Тёмная тема",
    command=dark_theme,
    font=("Segoe UI", 10, "bold"),
    cursor="hand2",
    relief="flat",
    bd=0,
    pady=10
)
dark_button.pack(
    side="left",
    expand=True,
    fill="x",
    padx=(5, 0)
)


theme_buttons = [
    light_button,
    dark_button
]


toggle_button = tk.Button(
    card,
    text="Переключить тему",
    command=toggle_theme,
    font=("Segoe UI", 11, "bold"),
    cursor="hand2",
    relief="flat",
    bd=0,
    pady=12
)
toggle_button.pack(fill="x", pady=(12, 5))


theme_status = tk.Label(
    card,
    text="Система готова к работе.",
    font=("Segoe UI", 10),
    bg="#24282D",
    fg="#B9D6B5",
    padx=10,
    pady=8
)
theme_status.pack(fill="x", pady=(10, 0))


footer = tk.Label(
    root,
    text="DESIGNED WITH ATTENTION TO DETAIL",
    font=("Segoe UI", 8),
    bg="#111315",
    fg="#A5A6A6"
)
footer.pack(pady=(0, 15))


apply_theme("dark")

root.mainloop()