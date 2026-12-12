import tkinter as tk


def show_position(event):
    label.config(text=f"x = {event.x}, y = {event.y}")


root = tk.Tk()
root.title("座標の確認")
root.resizable(False, False)

label = tk.Label(root, text="描画領域をクリックしてください．")
label.pack()

canvas = tk.Canvas(root, width=400, height=300,
                   bg="white", highlightthickness=0, borderwidth=0)
canvas.pack()

canvas.create_rectangle(20, 20, 100, 80, fill="skyblue")
canvas.create_oval(180, 130, 220, 170, fill="tomato", outline="")
canvas.bind("<Button-1>", show_position)

root.mainloop()
