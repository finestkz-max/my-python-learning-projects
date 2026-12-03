import tkinter as tk

root = tk.Tk()
root.title("Личный кабинет")
root.geometry("500x350")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
TEXT = "#3F3A4A"
WHITE = "#FFFFFF"
GREEN = "#4CAF50"

root.configure(bg=BG)

profile_window = None


def close_profile():
    global profile_window

    if profile_window is not None and profile_window.winfo_exists():
        profile_window.grab_release()
        profile_window.destroy()

    profile_window = None


def open_profile():
    global profile_window

    if profile_window is not None and profile_window.winfo_exists():
        profile_window.lift()
        profile_window.focus_force()
        return

    profile_window = tk.Toplevel(root)
    profile_window.title("Мой профиль")
    profile_window.geometry("450x400")
   
    profile_window.configure(bg=BG)

    profile_window.transient(root)
    profile_window.protocol("WM_DELETE_WINDOW", close_profile)

    title = tk.Label(
        profile_window,
        text="Мой профиль",
        font=("Arial", 22, "bold"),
        bg=BG,
        fg=PURPLE
    )
    title.pack(pady=32)

    info_frame = tk.Frame(
        profile_window,
        bg=WHITE,
        padx=32,
        pady=20
    )
    info_frame.pack(padx=32, fill="x")

    tk.Label(
        info_frame,
        text="ФИО:",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=TEXT
    ).grid(row=0, column=0, sticky="w", pady=10)

    tk.Label(
        info_frame,
        text="Айтбатыр Айжан Асхаткызы",
        font=("Arial", 12),
        bg=WHITE,
        fg=TEXT
    ).grid(row=0, column=1, sticky="w", padx=10)

    tk.Label(
        info_frame,
        text="Возраст:",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=TEXT
    ).grid(row=1, column=0, sticky="w", pady=10)

    tk.Label(
        info_frame,
        text="32 лет",
        font=("Arial", 12),
        bg=WHITE,
        fg=TEXT
    ).grid(row=1, column=1, sticky="w", padx=10)

    tk.Label(
        info_frame,
        text="Город:",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=TEXT
    ).grid(row=2, column=0, sticky="w", pady=10)

    tk.Label(
        info_frame,
        text="Алматы",
        font=("Arial", 12),
        bg=WHITE,
        fg=TEXT
    ).grid(row=2, column=1, sticky="w", padx=10)

    tk.Label(
        info_frame,
        text="Профессия:",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=TEXT
    ).grid(row=3, column=0, sticky="w", pady=10)

    tk.Label(
        info_frame,
        text="Python-разработчик",
        font=("Arial", 12),
        bg=WHITE,
        fg=TEXT
    ).grid(row=3, column=1, sticky="w", padx=10)

    close_button = tk.Button(
        profile_window,
        text="Закрыть",
        command=close_profile,
        font=("Arial", 12, "bold"),
        bg=PURPLE,
        fg=WHITE,
        activebackground="#58399A",
        activeforeground=WHITE,
        padx=35,
        pady=10,
        relief="flat",
        cursor="hand2"
    )
    close_button.pack(pady=32)

    profile_window.grab_set()


title = tk.Label(
    root,
    text="Личный кабинет",
    font=("Arial", 32, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=(45, 15))

welcome_label = tk.Label(
    root,
    text="Добро пожаловать, Айжан!",
    font=("Arial", 15),
    bg=BG,
    fg=TEXT
)
welcome_label.pack(pady=15)

profile_button = tk.Button(
    root,
    text="Мой профиль",
    command=open_profile,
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
profile_button.pack(pady=20)

root.mainloop()