import tkinter as tk
from tkinter import messagebox, filedialog

root = tk.Tk()
root.title("Моё приложение")
root.geometry("650x400")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)

current_name = "Admin"
current_theme = "Светлая"
current_avatar_path = "Не выбран"

settings_window = None


def update_main_window():
    name_label.config(
        text=f"Имя пользователя: {current_name}"
    )

    theme_label.config(
        text=f"Текущая тема: {current_theme}"
    )

    avatar_label.config(
        text=f"Путь к аватару: {current_avatar_path}"
    )


def close_settings():
    global settings_window

    if settings_window is not None:
        settings_window.destroy()
        settings_window = None


def open_settings():
    global settings_window

    if settings_window is not None and settings_window.winfo_exists():
        settings_window.lift()
        return

    settings_window = tk.Toplevel(root)
    settings_window.title("Настройки")
    settings_window.geometry("500x350")
    settings_window.resizable(False, False)
    settings_window.configure(bg=BG)

    settings_window.transient(root)
    settings_window.protocol(
        "WM_DELETE_WINDOW",
        close_settings
    )

    name_var = tk.StringVar(value=current_name)
    avatar_var = tk.StringVar(value=current_avatar_path)

    title = tk.Label(
        settings_window,
        text="Настройки приложения",
        font=("Arial", 21, "bold"),
        bg=BG,
        fg=PURPLE
    )
    title.pack(pady=20)

    form_frame = tk.Frame(
        settings_window,
        bg=WHITE,
        padx=25,
        pady=20
    )
    form_frame.pack(
        padx=25,
        fill="x"
    )

    name_title = tk.Label(
        form_frame,
        text="Имя пользователя:",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=TEXT
    )
    name_title.grid(
        row=0,
        column=0,
        sticky="w",
        pady=10
    )

    name_entry = tk.Entry(
        form_frame,
        textvariable=name_var,
        font=("Arial", 12),
        width=25
    )
    name_entry.grid(
        row=0,
        column=1,
        padx=10,
        pady=10
    )

    def choose_avatar():
        file_path = filedialog.askopenfilename(
            parent=settings_window,
            title="Выберите файл аватара",
            filetypes=[
                ("Изображения", "*.png *.jpg *.jpeg *.gif *.bmp"),
                ("Все файлы", "*.*")
            ]
        )

        if file_path:
            avatar_var.set(file_path)

    avatar_button = tk.Button(
        form_frame,
        text="Выбрать файл аватара",
        command=choose_avatar,
        font=("Arial", 10, "bold"),
        bg=LIGHT_PURPLE,
        fg=TEXT,
        padx=10,
        pady=7,
        relief="flat",
        cursor="hand2"
    )
    avatar_button.grid(
        row=1,
        column=0,
        columnspan=2,
        pady=10
    )

    avatar_preview = tk.Label(
        form_frame,
        textvariable=avatar_var,
        font=("Arial", 9),
        bg=WHITE,
        fg=TEXT,
        wraplength=380,
        justify="left"
    )
    avatar_preview.grid(
        row=2,
        column=0,
        columnspan=2,
        sticky="w",
        pady=5
    )

    buttons_frame = tk.Frame(
        settings_window,
        bg=BG
    )
    buttons_frame.pack(pady=20)

    def save_settings():
        global current_name, current_avatar_path

        new_name = name_var.get().strip()

        if not new_name:
            messagebox.showwarning(
                "Ошибка",
                "Введите имя пользователя.",
                parent=settings_window
            )
            return

        answer = messagebox.askyesno(
            "Сохранение настроек",
            "Вы хотите сохранить изменения?",
            parent=settings_window
        )

        if answer:
            current_name = new_name
            current_avatar_path = avatar_var.get()

            update_main_window()
            close_settings()

            messagebox.showinfo(
                "Настройки",
                "Настройки успешно сохранены!",
                parent=root
            )

    save_button = tk.Button(
        buttons_frame,
        text="Сохранить настройки",
        command=save_settings,
        font=("Arial", 11, "bold"),
        bg=PURPLE,
        fg=WHITE,
        padx=15,
        pady=9,
        relief="flat",
        cursor="hand2"
    )
    save_button.grid(
        row=0,
        column=0,
        padx=5
    )

    cancel_button = tk.Button(
        buttons_frame,
        text="Отмена",
        command=close_settings,
        font=("Arial", 11, "bold"),
        bg=LIGHT_PURPLE,
        fg=TEXT,
        padx=20,
        pady=9,
        relief="flat",
        cursor="hand2"
    )
    cancel_button.grid(
        row=0,
        column=1,
        padx=5
    )

    name_entry.focus_set()


title = tk.Label(
    root,
    text="Моё приложение",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=25)

info_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=25,
    pady=20
)
info_frame.pack(
    padx=35,
    fill="x"
)

name_label = tk.Label(
    info_frame,
    text=f"Имя пользователя: {current_name}",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT,
    anchor="w"
)
name_label.pack(
    fill="x",
    pady=8
)

theme_label = tk.Label(
    info_frame,
    text=f"Текущая тема: {current_theme}",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT,
    anchor="w"
)
theme_label.pack(
    fill="x",
    pady=8
)

avatar_label = tk.Label(
    info_frame,
    text=f"Путь к аватару: {current_avatar_path}",
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT,
    anchor="w",
    justify="left",
    wraplength=530
)
avatar_label.pack(
    fill="x",
    pady=8
)

settings_button = tk.Button(
    root,
    text="Настройки",
    command=open_settings,
    font=("Arial", 13, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#58399A",
    activeforeground=WHITE,
    padx=35,
    pady=12,
    relief="flat",
    cursor="hand2"
)
settings_button.pack(pady=25)

root.mainloop()