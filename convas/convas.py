import tkinter as tk

root = tk.Tk()
root.title("Геометрический рисунок")
root.geometry("650x480")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=600,
    height=400,
    bg="#DDF2FF",
    highlightthickness=1,
    highlightbackground="#777777"
)
canvas.pack(padx=20, pady=20)

canvas.create_text(
    300, 25,
    text="Мой уютный дом",
    font=("Arial", 18, "bold"),
    fill="#31516E"
)

canvas.create_arc(
    390, 35, 575, 205,
    start=0,
    extent=180,
    style=tk.ARC,
    outline="#F4A261",
    width=5
)

canvas.create_oval(
    470, 55, 530, 115,
    fill="#FFD166",
    outline="#E5A92B",
    width=2
)

canvas.create_line(
    500, 45, 500, 32,
    fill="#E5A92B",
    width=3
)
canvas.create_line(
    460, 83, 447, 83,
    fill="#E5A92B",
    width=3
)
canvas.create_line(
    540, 83, 553, 83,
    fill="#E5A92B",
    width=3
)
canvas.create_line(
    475, 60, 465, 50,
    fill="#E5A92B",
    width=3
)
canvas.create_line(
    525, 60, 535, 50,
    fill="#E5A92B",
    width=3
)

canvas.create_oval(
    45, 65, 105, 110,
    fill="white",
    outline="#B6D9ED",
    width=2
)
canvas.create_oval(
    75, 48, 135, 105,
    fill="white",
    outline="#B6D9ED",
    width=2
)
canvas.create_oval(
    110, 68, 160, 110,
    fill="white",
    outline="#B6D9ED",
    width=2
)

canvas.create_oval(
    245, 80, 295, 115,
    fill="white",
    outline="#B6D9ED",
    width=2
)
canvas.create_oval(
    275, 62, 325, 110,
    fill="white",
    outline="#B6D9ED",
    width=2
)
canvas.create_oval(
    305, 80, 345, 115,
    fill="white",
    outline="#B6D9ED",
    width=2
)

canvas.create_rectangle(
    0, 320, 600, 400,
    fill="#79B85A",
    outline="#548A3C"
)

canvas.create_rectangle(
    200, 205, 380, 340,
    fill="#F6D7A7",
    outline="#976B43",
    width=3
)

canvas.create_polygon(
    175, 215,
    290, 125,
    405, 215,
    fill="#C96B53",
    outline="#8E4436",
    width=3
)

canvas.create_rectangle(
    225, 235, 270, 280,
    fill="#8ED6F2",
    outline="#6D777D",
    width=3
)

canvas.create_line(
    247, 235, 247, 280,
    fill="#6D777D",
    width=2
)
canvas.create_line(
    225, 257, 270, 257,
    fill="#6D777D",
    width=2
)

canvas.create_rectangle(
    305, 235, 350, 280,
    fill="#8ED6F2",
    outline="#6D777D",
    width=3
)

canvas.create_line(
    327, 235, 327, 280,
    fill="#6D777D",
    width=2
)
canvas.create_line(
    305, 257, 350, 257,
    fill="#6D777D",
    width=2
)

canvas.create_rectangle(
    270, 290, 310, 340,
    fill="#9B6747",
    outline="#69442F",
    width=3
)

canvas.create_oval(
    410, 220, 465, 275,
    fill="#4E9B50",
    outline="#31733A",
    width=2
)
canvas.create_oval(
    435, 190, 490, 250,
    fill="#5EB85E",
    outline="#31733A",
    width=2
)
canvas.create_oval(
    465, 220, 515, 275,
    fill="#4E9B50",
    outline="#31733A",
    width=2
)

canvas.create_rectangle(
    450, 270, 475, 330,
    fill="#976342",
    outline="#69442F",
    width=2
)

canvas.create_line(
    30, 350, 570, 350,
    fill="#4D913F",
    width=2
)

canvas.create_line(
    30, 375, 570, 375,
    fill="#4D913F",
    width=2
)

canvas.create_oval(
    65, 335, 82, 352,
    fill="#EF476F",
    outline="#C52E52"
)
canvas.create_oval(
    83, 365, 100, 382,
    fill="#FFD166",
    outline="#D5A63E"
)
canvas.create_oval(
    125, 342, 142, 359,
    fill="#7B61A8",
    outline="#5E4588"
)

canvas.create_text(
    300, 390,
    text="Летний день",
    font=("Arial", 11, "italic"),
    fill="#FFFFFF"
)

root.mainloop()