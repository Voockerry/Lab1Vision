import tkinter as tk
import numpy as np
import math
def rot_mat(t_rad):
    c, s = math.cos(t_rad), math.sin(t_rad)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def msh_mat(s):
    return np.array([[s, 0, 0], [0, s, 0], [0, 0, 1]])
def pere_mat(x, y):
    return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]])
WIDTH, HEIGHT = 800, 800
root = tk.Tk()
root.title("Lab 1.1")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='black')
canvas.pack()

original_romb = np.array([[0, 60, 0, -60], [100, 0, -100, 0], [1, 1, 1, 1]])

STEPS_1, STEPS_2 = 120, 100
START_POS = np.array([120, 120])
TARGET_1 = np.array([WIDTH - 120, 120])
TARGET_2 = np.array([WIDTH / 2, HEIGHT / 2])
MOVE_VEC_1 = (TARGET_1 - START_POS) / STEPS_1
MOVE_VEC_2 = (TARGET_2 - TARGET_1) / STEPS_2

phase = 1  # 1: рух, 2: очікування, 3: трансформація
step = 0
current_romb = pere_mat(START_POS[0], START_POS[1]) @ original_romb
canvas_item_id, text_id = None, None
def animate():
    global phase, step, current_romb, canvas_item_id, text_id

    if phase == 1:
        if step < STEPS_1:
            transform = pere_mat(MOVE_VEC_1[0], MOVE_VEC_1[1])
        elif step < STEPS_1 + STEPS_2:
            transform = pere_mat(MOVE_VEC_2[0], MOVE_VEC_2[1])
        else:
            phase = 2
            text_id = canvas.create_text(WIDTH / 2, 40, text="Клікніть, щоб почати обертання", fill="white",
                                         font=("Arial", 14))
        if phase == 1:
            current_romb = transform @ current_romb
            step += 1
    elif phase == 3:
        center = TARGET_2
        angle = math.radians(step * 0.8)
        scale = 1 + 0.5 * math.sin(step * 0.03)

        final_original_pos = pere_mat(center[0], center[1]) @ original_romb
        transform = pere_mat(center[0], center[1]) @ rot_mat(angle) @ msh_mat(scale) @ pere_mat(-center[0], -center[1])
        current_romb = transform @ final_original_pos
        step += 1
    if canvas_item_id: canvas.delete(canvas_item_id)
    points = []
    for i in range(current_romb.shape[1]):
        points.extend([current_romb[0, i], HEIGHT - current_romb[1, i]])
    canvas_item_id = canvas.create_polygon(points, fill='cyan', outline='white')
    if phase != 2: root.after(16, animate)
def on_click(event):
    global phase, step
    if phase == 2:
        phase, step = 3, 0
        if text_id: canvas.delete(text_id)
        animate()
canvas.bind("<Button-1>", on_click)
animate()
root.mainloop()