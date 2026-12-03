import tkinter as tk
from tkinter import messagebox
from tkinter import font

root = tk.Tk()
root.title("Premium Store | iPhone 15")
root.geometry("650x800")
root.resizable(False, False)

BG = "#111315"
CARD = "#1B1E22"
PANEL = "#24282D"
GOLD = "#C6A66B"
LIGHT_GOLD = "#E0C995"
CREAM = "#F3EFE6"
MUTED = "#A5A6A6"
BORDER = "#353940"
BLACK = "#171819"

root.configure(bg=BG)

brand_font = font.Font(
    root=root,
    family="Segoe UI",
    size=10,
    weight="bold"
)

title_font = font.Font(
    root=root,
    family="Georgia",
    size=27,
    weight="bold"
)

description_font = font.Font(
    root=root,
    family="Segoe UI",
    size=10
)

specs_font = font.Font(
    root=root,
    family="Segoe UI",
    size=11
)

price_font = font.Font(
    root=root,
    family="Georgia",
    size=25,
    weight="bold"
)

old_price_font = font.Font(
    root=root,
    family="Segoe UI",
    size=12,
    overstrike=True
)

button_font = font.Font(
    root=root,
    family="Segoe UI",
    size=11,
    weight="bold"
)


def buy_product():
    messagebox.showinfo(
        "Premium Store",
        "iPhone 15 добавлен в ваш список покупок.\n\n"
        "Цена: 399 990 ₸"
    )


def button_enter(event):
    buy_button.config(
        bg=LIGHT_GOLD
    )


def button_leave(event):
    buy_button.config(
        bg=GOLD
    )


header = tk.Frame(
    root,
    bg=BG
)
header.pack(
    fill="x",
    padx=35,
    pady=(22, 15)
)

brand_label = tk.Label(
    header,
    text="A T E L I E R   /   T E C H N O L O G Y",
    font=brand_font,
    bg=BG,
    fg=GOLD
)
brand_label.pack()

header_line = tk.Frame(
    root,
    bg=BORDER,
    height=1
)
header_line.pack(
    fill="x",
    padx=45
)

card = tk.Frame(
    root,
    bg=CARD,
    padx=35,
    pady=20,
    highlightbackground=BORDER,
    highlightthickness=1
)
card.pack(
    padx=55,
    pady=22,
    fill="both",
    expand=True
)

category_label = tk.Label(
    card,
    text="THE SIGNATURE COLLECTION",
    font=("Segoe UI", 9, "bold"),
    bg=CARD,
    fg=MUTED
)
category_label.pack(pady=(3, 12))

product_visual = tk.Canvas(
    card,
    width=155,
    height=125,
    bg=PANEL,
    highlightthickness=1,
    highlightbackground="#48433A"
)
product_visual.pack(pady=5)

product_visual.create_rectangle(
    47, 7, 108, 119,
    fill=BLACK,
    outline=GOLD,
    width=2
)

product_visual.create_rectangle(
    53, 16, 102, 110,
    fill="#292E34",
    outline="#555B62",
    width=1
)

product_visual.create_rectangle(
    67, 11, 89, 14,
    fill=GOLD,
    outline=GOLD
)

product_visual.create_text(
    77, 61,
    text="15",
    font=("Georgia", 31, "bold"),
    fill=LIGHT_GOLD
)

product_visual.create_oval(
    73, 113, 81, 121,
    fill=GOLD,
    outline=GOLD
)

product_label = tk.Label(
    card,
    text="iPhone 15",
    font=title_font,
    bg=CARD,
    fg=CREAM
)
product_label.pack(pady=(15, 4))

description_label = tk.Label(
    card,
    text="Икона стиля. Технологии будущего.",
    font=description_font,
    bg=CARD,
    fg=MUTED
)
description_label.pack(pady=(0, 17))

separator = tk.Frame(
    card,
    bg=BORDER,
    height=1
)
separator.pack(fill="x", pady=3)

specs_frame = tk.Frame(
    card,
    bg=PANEL,
    padx=20,
    pady=12
)
specs_frame.pack(
    fill="x",
    pady=16
)

memory_row = tk.Frame(
    specs_frame,
    bg=PANEL
)
memory_row.pack(
    fill="x",
    pady=5
)

tk.Label(
    memory_row,
    text="ПАМЯТЬ",
    font=("Segoe UI", 9, "bold"),
    bg=PANEL,
    fg=MUTED
).pack(side="left")

tk.Label(
    memory_row,
    text="128 GB",
    font=specs_font,
    bg=PANEL,
    fg=CREAM
).pack(side="right")

screen_row = tk.Frame(
    specs_frame,
    bg=PANEL
)
screen_row.pack(
    fill="x",
    pady=5
)

tk.Label(
    screen_row,
    text="ДИСПЛЕЙ",
    font=("Segoe UI", 9, "bold"),
    bg=PANEL,
    fg=MUTED
).pack(side="left")

tk.Label(
    screen_row,
    text='6.1"',
    font=specs_font,
    bg=PANEL,
    fg=CREAM
).pack(side="right")

price_frame = tk.Frame(
    card,
    bg=CARD
)
price_frame.pack(pady=(0, 12))

old_price_label = tk.Label(
    price_frame,
    text="449 990 ₸",
    font=old_price_font,
    bg=CARD,
    fg=MUTED
)
old_price_label.pack()

price_label = tk.Label(
    price_frame,
    text="399 990 ₸",
    font=price_font,
    bg=CARD,
    fg=GOLD
)
price_label.pack(pady=3)

discount_label = tk.Label(
    price_frame,
    text="SPECIAL PRICE  /  СПЕЦИАЛЬНАЯ ЦЕНА",
    font=("Segoe UI", 8, "bold"),
    bg=CARD,
    fg=LIGHT_GOLD
)
discount_label.pack(pady=3)

buy_button = tk.Button(
    card,
    text="ПРИОБРЕСТИ",
    command=buy_product,
    font=button_font,
    bg=GOLD,
    fg=BLACK,
    activebackground=LIGHT_GOLD,
    activeforeground=BLACK,
    padx=30,
    pady=12,
    relief="flat",
    bd=0,
    cursor="hand2"
)
buy_button.pack(
    fill="x",
    pady=(8, 12)
)

buy_button.bind(
    "<Enter>",
    button_enter
)

buy_button.bind(
    "<Leave>",
    button_leave
)

footer = tk.Label(
    root,
    text="DESIGNED FOR THOSE WHO VALUE DETAILS",
    font=("Segoe UI", 8),
    bg=BG,
    fg=MUTED
)
footer.pack(pady=(0, 14))

root.mainloop()