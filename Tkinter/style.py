import tkinter as tk
from tkinter import messagebox, font

root = tk.Tk()
root.title("Моя визитка")
root.geometry("650x600")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
DARK_PURPLE = "#493078"
MINT = "#B9F3E4"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#27856E"

root.configure(bg=BG)

name_font = font.Font(
    root,
    family="Arial",
    size=24,
    weight="bold"
)

profession_font = font.Font(
    root,
    family="Verdana",
    size=14,
    weight="bold"
)

info_font = font.Font(
    root,
    family="Arial",
    size=12
)

underlined_font = font.Font(
    root,
    family="Arial",
    size=12,
    underline=True
)

strikethrough_font = font.Font(
    root,
    family="Arial",
    size=10,
    overstrike=True
)


def show_contacts():
    messagebox.showinfo(
        "Мои контакты",
        "Айтбатыр Айжан Асхаткызы\n\n"
        "Город: Алматы\n"
        "Телефон: 87059954433\n"
        "Email:  finest.kz@gmail.com"
    )


title_label = tk.Label(
    root,
    text="МОЯ ВИЗИТКА",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=GREEN
)
title_label.pack(pady=(25, 5))


card = tk.Frame(
    root,
    bg=WHITE,
    padx=30,
    pady=25,
    highlightbackground=MINT,
    highlightthickness=2
)
card.pack(
    padx=40,
    pady=15,
    fill="both",
    expand=True
)


name_label = tk.Label(
    card,
    text="Айтбатыр Айжан Асхаткызы",
    font=name_font,
    bg=WHITE,
    fg=DARK_PURPLE,
    wraplength=520
)
name_label.pack(pady=(15, 10))


profession_label = tk.Label(
    card,
    text="Специалист службы поддержки",
    font=profession_font,
    bg=WHITE,
    fg=PURPLE
)
profession_label.pack(pady=5)


city_label = tk.Label(
    card,
    text="📍 Алматы  |  32 года",
    font=info_font,
    bg=WHITE,
    fg=GREEN
)
city_label.pack(pady=8)


separator = tk.Frame(
    card,
    bg=MINT,
    height=2
)
separator.pack(
    fill="x",
    pady=15
)


about_title = tk.Label(
    card,
    text="Обо мне",
    font=("Arial", 15, "bold"),
    bg=WHITE,
    fg=DARK_PURPLE
)
about_title.pack(pady=5)


about_text = tk.Label(
    card,
    text=(
        "Изучаю Python, пишу скрипты и автоматизирую задачи.\n"
        "Работаю с проверками качества и аналитикой.\n"
        "Опытный пользователь ПК и Excel."
    ),
    font=info_font,
    bg=WHITE,
    fg=TEXT,
    justify="center",
    wraplength=520
)
about_text.pack(pady=10)


python_label = tk.Label(
    card,
    text="Python — мой путь в автоматизацию",
    font=underlined_font,
    bg=WHITE,
    fg=GREEN
)
python_label.pack(pady=8)


routine_label = tk.Label(
    card,
    text="Рутина без автоматизации",
    font=strikethrough_font,
    bg=WHITE,
    fg=TEXT
)
routine_label.pack(pady=3)


contacts_button = tk.Button(
    card,
    text="Показать контакты",
    command=show_contacts,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=DARK_PURPLE,
    activeforeground=WHITE,
    padx=30,
    pady=12,
    relief="flat",
    cursor="hand2"
)
contacts_button.pack(pady=20)


footer = tk.Label(
    root,
    text="Учусь • Проверяю • Анализирую • Автоматизирую",
    font=("Arial", 10, "italic"),
    bg=BG,
    fg=PURPLE
)
footer.pack(pady=(0, 15))


root.mainloop()