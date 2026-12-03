from tkinter import *
import random
from datetime import date
from PIL import Image, ImageTk, ImageSequence
import pygame

# ---------------- МУЗЫКА ----------------

pygame.mixer.init()
pygame.mixer.music.load(r"C:\Users\fines\music.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# ---------------- ОКНО ----------------

root = Tk()
root.title("Для моего любимого ❤️")
root.geometry("900x650")
root.configure(bg="#fff0f5")

# ---------------- ДНИ ВМЕСТЕ ----------------

start_date = date(2025, 6, 15)
today = date.today()

days = (today - start_date).days

canvas = Canvas(
    root,
    width=900,
    height=650,
    bg="#fff0f5",
    highlightthickness=0
)

canvas.pack(fill="both", expand=True)

canvas.create_text(
    450,
    340,
    text="♡ Обожаю тебя ♡",
    font=("Comic Sans MS", 36, "bold"),
    fill="#ff66b3"
)

canvas.create_text(
    450,
    390,
    text=f"Уже {days} дней ❤️",
    font=("Arial", 22, "bold"),
    fill="#ff3399"
)

canvas.create_text(
    450,
    430,
    text="Любишь? ❤️ Простишь? 🥺",
    font=("Comic Sans MS", 18, "bold"),
    fill="#ff66b3"
)

# ---------------- GIF ----------------

gif = Image.open(r"C:\Users\fines\cats.gif.gif")

frames = []

for frame in ImageSequence.Iterator(gif):
    frame = frame.resize((250, 250))
    frames.append(ImageTk.PhotoImage(frame))

gif_label = Label(root, bg="#fff0f5")
gif_label.place(x=325, y=20)

def animate_gif(frame_num=0):
    gif_label.config(image=frames[frame_num])

    root.after(
        100,
        lambda: animate_gif((frame_num + 1) % len(frames))
    )

# ---------------- СЕРДЕЧКИ ----------------

hearts = []

def create_heart():
    x = random.randint(30, 870)

    size = random.randint(12, 24)

    heart = canvas.create_text(
        x,
        670,
        text="♥",
        fill="red",
        font=("Arial", size, "bold")
    )

    hearts.append(heart)

def animate_hearts():

    if random.random() < 0.35:
        create_heart()

    for heart in hearts[:]:

        canvas.move(heart, 0, -4)

        x, y = canvas.coords(heart)

        if y < -20:
            canvas.delete(heart)
            hearts.remove(heart)

    root.after(40, animate_hearts)

# ---------------- ДА ----------------

def yes():

    popup = Toplevel(root)

    popup.geometry("500x250")

    Label(
        popup,
        text="❤️ Я знала ❤️\n\nОбожаю тебя 🐱💕",
        font=("Arial", 18, "bold")
    ).pack(expand=True)

Button(
    root,
    text="Да ❤️",
    font=("Arial", 16, "bold"),
    bg="#ff66b3",
    fg="#ffe6f2",
    activebackground="#ff99cc",
    activeforeground="white",
    width=10,
    relief="flat",
    command=yes
).place(x=250, y=500)

# ---------------- НЕТ ----------------

def move_button(event):

    x = random.randint(50, 750)
    y = random.randint(450, 560)

    no_btn.place(x=x, y=y)

no_btn = Button(
    root,
    text="Нет 😈",
    font=("Arial", 16, "bold"),
    bg="#ff66b3",
    fg="white",
    activebackground="#ff99cc",
    activeforeground="white",
    width=10,
    relief="flat"
)

no_btn.place(x=500, y=500)

no_btn.bind("<Enter>", move_button)

# ---------------- СЮРПРИЗ ----------------

def surprise():

    popup = Toplevel(root)
    popup.title("❤️")
    popup.geometry("1000x700")

    photo = Image.open(r"C:\Users\fines\our_photo.jpg")
    photo = photo.resize((1000, 700))

    bg = ImageTk.PhotoImage(photo)

    canvas2 = Canvas(
        popup,
        width=1000,
        height=700,
        highlightthickness=0
    )

    canvas2.pack(fill="both", expand=True)

    canvas2.bg = bg
    canvas2.create_image(
        0,
        0,
        image=bg,
        anchor="nw"
    )

    text = """
Спасибо тебе ❤️
За терпение.
За заботу.
За то, что принимаешь меня
такой, какая я есть.
Спасибо за каждый день рядом.
С тобой мир становится теплее,
а сердце спокойнее.
Обожаю тебя очень сильно ❤️
Твоя любимая зануда 🐱💕
"""

    text_id = canvas2.create_text(
        500,
        850,  # старт ниже окна
        text=text,
        fill="white",
        font=("Gabriola", 34),
        justify="center"
    )

    def scroll():

        canvas2.move(text_id, 0, -1)

        x, y = canvas2.coords(text_id)

        if y > -200:
            popup.after(35, scroll)

    scroll()
    
Button(
    root,
    text="Нажми сюда ❤️",
    font=("Arial", 18, "bold"),
    bg="#ff4d94",
    fg="white",
    activebackground="#ff80bf",
    activeforeground="white",
    relief="flat",
    padx=30,
    pady=12,
    command=surprise
).place(x=300, y=560)

# ---------------- ЗАПУСК ----------------

animate_gif()
animate_hearts()

root.mainloop()