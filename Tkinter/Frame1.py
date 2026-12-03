import tkinter as tk


root = tk.Tk()
root.title("Список задач")
root.geometry("600x500")
root.resizable(False, False)

BG = "#F5F0FF"
PURPLE = "#6C4AB6"
LIGHT_PURPLE = "#E9DFFF"
WHITE = "#FFFFFF"
TEXT = "#3F3A4A"
RED = "#D9536F"
GREEN = "#4CAF7A"

root.config(bg=BG)


title_label = tk.Label(
    root,
    text="Мой список задач",
    font=("Arial", 20, "bold"),
    fg=PURPLE,
    bg=BG
)
title_label.pack(pady=20)


input_frame = tk.Frame(
    root,
    bg=BG
)
input_frame.pack(pady=10)


task_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=35
)
task_entry.grid(row=0, column=0, padx=10)


def add_task():
    task = task_entry.get().strip()

    if task:
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        selected_label.config(
            text="Задача добавлена",
            fg=GREEN
        )


add_button = tk.Button(
    input_frame,
    text="Добавить",
    command=add_task,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#573995",
    activeforeground=WHITE,
    relief="flat",
    padx=15,
    pady=5
)
add_button.grid(row=0, column=1)


list_frame = tk.Frame(
    root,
    bg=BG
)
list_frame.pack(pady=15)


task_listbox = tk.Listbox(
    list_frame,
    font=("Arial", 12),
    width=45,
    height=10,
    selectmode=tk.EXTENDED,
    bg=WHITE,
    fg=TEXT,
    selectbackground=LIGHT_PURPLE,
    selectforeground=TEXT
)
task_listbox.pack()


def show_selected(event=None):
    selected = task_listbox.curselection()

    if selected:
        task = task_listbox.get(selected[0])
        selected_label.config(
            text=f"Выбрано: {task}",
            fg=PURPLE
        )
    else:
        selected_label.config(
            text="Задача не выбрана",
            fg=RED
        )


task_listbox.bind("<<ListboxSelect>>", show_selected)


button_frame = tk.Frame(
    root,
    bg=BG
)
button_frame.pack(pady=10)


def delete_task():
    selected = task_listbox.curselection()

    if not selected:
        selected_label.config(
            text="Выберите задачу для удаления",
            fg=RED
        )
        return

    for index in reversed(selected):
        task_listbox.delete(index)

    selected_label.config(
        text="Задача удалена",
        fg=GREEN
    )


def clear_tasks():
    task_listbox.delete(0, tk.END)

    selected_label.config(
        text="Все задачи удалены",
        fg=GREEN
    )


delete_button = tk.Button(
    button_frame,
    text="Удалить",
    command=delete_task,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#B83F58",
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=7
)
delete_button.grid(row=0, column=0, padx=10)


clear_button = tk.Button(
    button_frame,
    text="Очистить всё",
    command=clear_tasks,
    font=("Arial", 11, "bold"),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    activebackground="#D8C5F5",
    relief="flat",
    padx=20,
    pady=7
)
clear_button.grid(row=0, column=1, padx=10)


selected_label = tk.Label(
    root,
    text="Задача не выбрана",
    font=("Arial", 11, "italic"),
    fg=PURPLE,
    bg=BG
)
selected_label.pack(pady=10)


root.bind("<Return>", lambda event: add_task())

root.mainloop()