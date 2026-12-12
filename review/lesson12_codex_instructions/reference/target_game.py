import random
import tkinter as tk

WIDTH = 400
HEIGHT = 300
RADIUS = 20
GOAL = 5

score = 0
target_x = WIDTH // 2
target_y = HEIGHT // 2


def draw():
    canvas.delete("all")
    status.config(text=f"得点：{score} / {GOAL}")

    if score >= GOAL:
        canvas.create_text(WIDTH // 2, HEIGHT // 2,
                           text="クリア！", font=("TkDefaultFont", 24))
    else:
        canvas.create_oval(target_x - RADIUS, target_y - RADIUS,
                           target_x + RADIUS, target_y + RADIUS,
                           fill="tomato", outline="")


def is_hit(x, y, cx, cy, radius):
    return (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2


def on_click(event):
    global score, target_x, target_y

    if score >= GOAL:
        return

    if not is_hit(event.x, event.y, target_x, target_y, RADIUS):
        status.config(text=f"得点：{score} / {GOAL}（はずれ）")
        return

    score += 1
    if score < GOAL:
        target_x = random.randint(RADIUS, WIDTH - RADIUS)
        target_y = random.randint(RADIUS, HEIGHT - RADIUS)

    draw()


def restart():
    global score, target_x, target_y
    score = 0
    target_x = WIDTH // 2
    target_y = HEIGHT // 2
    draw()


root = tk.Tk()
root.title("ターゲットクリックゲーム")
root.resizable(False, False)

status = tk.Label(root)
status.pack()

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                   bg="white", highlightthickness=0, borderwidth=0)
canvas.pack()

button = tk.Button(root, text="もう一度", command=restart)
button.pack()

canvas.bind("<Button-1>", on_click)

draw()
root.mainloop()
