import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Авторизация")
root.geometry("450x350")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
RED = "#D9534F"
GREEN = "#4CAF50"

root.configure(bg=BG)

CORRECT_LOGIN = "admin"
CORRECT_PASSWORD = "12345"

profile_window = None


def close_profile():
    global profile_window

    if profile_window is not None:
        profile_window.grab_release()
        profile_window.destroy()
        profile_window = None


def open_profile(username):
    global profile_window

    if profile_window is not None and profile_window.winfo_exists():
        profile_window.lift()
        return

    profile_window = tk.Toplevel(root)
    profile_window.title("Личный кабинет")
    profile_window.geometry("400x280")
    profile_window.resizable(False, False)
    profile_window.configure(bg=BG)

    profile_window.transient(root)
    profile_window.protocol(
        "WM_DELETE_WINDOW",
        close_profile
    )

    welcome_label = tk.Label(
        profile_window,
        text=f"Добро пожаловать, {username}!",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=PURPLE
    )
    welcome_label.pack(pady=45)

    info_label = tk.Label(
        profile_window,
        text="Вы успешно вошли в систему.",
        font=("Arial", 12),
        bg=BG,
        fg=TEXT
    )
    info_label.pack(pady=10)

    exit_button = tk.Button(
        profile_window,
        text="Выйти",
        command=close_profile,
        font=("Arial", 12, "bold"),
        bg=RED,
        fg=WHITE,
        padx=35,
        pady=10,
        relief="flat",
        cursor="hand2"
    )
    exit_button.pack(pady=20)

    profile_window.grab_set()
    profile_window.focus_set()


def login():
    username = login_entry.get().strip()
    password = password_entry.get()

    if username == CORRECT_LOGIN and password == CORRECT_PASSWORD:
        messagebox.showinfo(
            "Авторизация",
            "Вы успешно авторизовались!"
        )

        open_profile(username)

    else:
        messagebox.showerror(
            "Ошибка авторизации",
            "Неверный логин или пароль."
        )


title = tk.Label(
    root,
    text="Авторизация",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=25)

form_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=25,
    pady=20
)
form_frame.pack(padx=30, fill="x")

login_label = tk.Label(
    form_frame,
    text="Логин:",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
login_label.grid(
    row=0,
    column=0,
    sticky="w",
    pady=12
)

login_entry = tk.Entry(
    form_frame,
    font=("Arial", 12),
    width=25
)
login_entry.grid(
    row=0,
    column=1,
    padx=10,
    pady=12
)

password_label = tk.Label(
    form_frame,
    text="Пароль:",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=TEXT
)
password_label.grid(
    row=1,
    column=0,
    sticky="w",
    pady=12
)

password_entry = tk.Entry(
    form_frame,
    font=("Arial", 12),
    width=25,
    show="*"
)
password_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=12
)

login_button = tk.Button(
    root,
    text="Войти",
    command=login,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#58399A",
    activeforeground=WHITE,
    padx=40,
    pady=10,
    relief="flat",
    cursor="hand2"
)
login_button.pack(pady=25)

password_entry.bind(
    "<Return>",
    lambda event: login()
)

login_entry.focus_set()

root.mainloop()