import tkinter as tk
from time import monotonic

WIDTH = 480
HEIGHT = 320
PLAYER_RADIUS = 12
OBSTACLE_RADIUS = 18
GOAL_TIME = 15
ITEM_RADIUS = 8
INITIAL_ITEMS = [(60, 260), (240, 60), (420, 260)]
INTERVAL = 30  # ミリ秒

# 各要素は [中心の x, 中心の y, x 方向の速度, y 方向の速度]
INITIAL_OBSTACLES = [(100, 80, 100, 60),
                     (380, 130, -85, 80),
                     (240, 180, 70, -90)]

player_x = WIDTH / 2
player_y = HEIGHT - 30
obstacles = [list(item) for item in INITIAL_OBSTACLES]
items = INITIAL_ITEMS.copy()
state = "ready"
start_time = 0.0
last_time = 0.0
elapsed = 0.0


def clamp(value, lower, upper):
    return max(lower, min(upper, value))


def advance_axis(position, velocity, dt, lower, upper):
    position = position + velocity * dt
    if position <= lower:
        return lower, abs(velocity)
    if position >= upper:
        return upper, -abs(velocity)
    return position, velocity


def is_hit(px, py, ox, oy):
    return (px - ox) ** 2 + (py - oy) ** 2 <= (PLAYER_RADIUS + OBSTACLE_RADIUS) ** 2


def draw_circle(x, y, radius, color):
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                       fill=color, outline="")


def draw():
    canvas.delete("all")
    status.config(text=f"経過時間：{elapsed:.1f} / {GOAL_TIME} 秒，取得：{len(INITIAL_ITEMS) - len(items)} / {len(INITIAL_ITEMS)}")
    for x, y in items:
        draw_circle(x, y, ITEM_RADIUS, "gold")
    for x, y, vx, vy in obstacles:
        draw_circle(x, y, OBSTACLE_RADIUS, "tomato")
    draw_circle(player_x, player_y, PLAYER_RADIUS, "royalblue")
    messages = {"ready": "スタートを押してください．",
                "win": "クリア！", "lose": "ゲームオーバー",
                "incomplete": "アイテム不足"}
    if state in messages:
        canvas.create_text(WIDTH / 2, HEIGHT - 15,
                           text=messages[state], font=("TkDefaultFont", 14))


def check_end(now):
    global state, elapsed
    elapsed = min(GOAL_TIME, max(0.0, now - start_time))
    for x, y, vx, vy in obstacles:
        if is_hit(player_x, player_y, x, y):
            state = "lose"
            return
    if elapsed >= GOAL_TIME:
        state = "win" if not items else "incomplete"
        return
    # 障害物との接触がなく，制限時間内の場合だけ取得する．
    for x, y in items[:]:
        if (player_x - x) ** 2 + (player_y - y) ** 2 <= (PLAYER_RADIUS + ITEM_RADIUS) ** 2:
            items.remove((x, y))


def move_player(x, y, now):
    global player_x, player_y
    if state != "playing":
        return
    player_x = clamp(x, PLAYER_RADIUS, WIDTH - PLAYER_RADIUS)
    player_y = clamp(y, PLAYER_RADIUS, HEIGHT - PLAYER_RADIUS)
    check_end(now)
    draw()


def on_move(event):
    move_player(event.x, event.y, monotonic())


def update_game(now):
    global last_time
    if state != "playing":
        return
    # 長い停止の直後に障害物が大きく飛ばないようにする．
    dt = clamp(now - last_time, 0.0, 0.1)
    last_time = now
    for obstacle in obstacles:
        x, y, vx, vy = obstacle
        x, vx = advance_axis(x, vx, dt, OBSTACLE_RADIUS, WIDTH - OBSTACLE_RADIUS)
        y, vy = advance_axis(y, vy, dt, OBSTACLE_RADIUS, HEIGHT - OBSTACLE_RADIUS)
        obstacle[:] = [x, y, vx, vy]
    check_end(now)
    draw()


def tick():
    update_game(monotonic())
    root.after(INTERVAL, tick)


def start_game(now=None):
    global player_x, player_y, obstacles, items, state, start_time, last_time, elapsed
    if now is None:
        now = monotonic()
    player_x = WIDTH / 2
    player_y = HEIGHT - 30
    obstacles = [list(item) for item in INITIAL_OBSTACLES]
    items = INITIAL_ITEMS.copy()
    state = "playing"
    start_time = now
    last_time = now
    elapsed = 0.0
    draw()


def main():
    global root, canvas, status
    root = tk.Tk()
    root.title("動く障害物の回避ゲーム")
    root.resizable(False, False)
    status = tk.Label(root)
    status.pack()
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white",
                       highlightthickness=0, borderwidth=0)
    canvas.pack()
    tk.Button(root, text="スタート／もう一度", command=start_game).pack()
    canvas.bind("<Motion>", on_move)
    draw()
    root.after(INTERVAL, tick)  # 最初に1回だけ予約する．
    root.mainloop()


if __name__ == "__main__":
    main()
