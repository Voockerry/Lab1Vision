import tkinter as tk
import numpy as np
import math
import random
WIDTH, HEIGHT = 800, 800
root = tk.Tk()

root.title("Lab 1.2")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='black')
canvas.pack()
length, width, height = 150, 80, 250
lx, wy, hz = length / 2, width / 2, height / 2
initial_parallelepiped = np.array([
    [-lx, lx, lx, -lx, -lx, lx, lx, -lx],
    [-wy, -wy, wy, wy, -wy, -wy, wy, wy],
    [-hz, -hz, -hz, -hz, hz, hz, hz, hz],
    [1, 1, 1, 1, 1, 1, 1, 1]
])
parallelepiped_faces = [
    (0, 1, 2, 3), (4, 5, 6, 7), (0, 3, 7, 4),
    (1, 2, 6, 5), (0, 1, 5, 4), (3, 2, 6, 7)
]
def translation_matrix(dx, dy, dz):
    return np.array([[1, 0, 0, dx], [0, 1, 0, dy], [0, 0, 1, dz], [0, 0, 0, 1]])
def rotation_matrix_x(angle_rad):
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    return np.array([
        [1, 0, 0, 0],
        [0, c, -s, 0],
        [0, s, c, 0],
        [0, 0, 0, 1]
    ])
def rotation_matrix_y(angle_rad):
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    return np.array([
        [c, 0, s, 0],
        [0, 1, 0, 0],
        [-s, 0, c, 0],
        [0, 0, 0, 1]
    ])
def rotation_matrix_z(angle_rad):
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    return np.array([
        [c, -s, 0, 0],
        [s, c, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
def create_isometric_projection_matrix():
    angle_y, angle_x = math.radians(45), math.radians(35.264)
    cy, sy = math.cos(angle_y), math.sin(angle_y)
    cx, sx = math.cos(angle_x), math.sin(angle_x)
    rot_y = np.array([[cy, 0, sy, 0], [0, 1, 0, 0], [-sy, 0, cy, 0], [0, 0, 0, 1]])
    rot_x = np.array([[1, 0, 0, 0], [0, cx, -sx, 0], [0, sx, cx, 0], [0, 0, 0, 1]])
    projection_2d = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]])
    return projection_2d @ rot_x @ rot_y
step = 0
current_pos = np.array([WIDTH / 2, HEIGHT / 2])
current_color = "#FFFFFF"
fade_factor = 1.0
def animate():
    global step, current_pos, current_color, fade_factor
    canvas.delete("all")
    if step % 150 == 0:
        current_pos[0] = random.randint(200, WIDTH - 200)
        current_pos[1] = random.randint(200, HEIGHT - 200)
        current_color = f'#{random.randint(0, 0xFFFFFF):06x}'
    fade_factor = (math.sin(step * 0.05) + 1) / 2
    angle_x = math.radians(step * 0.8)
    angle_y = math.radians(step * 1.2)
    angle_z = math.radians(step * 1.5)
    rot_matrix_x = rotation_matrix_x(angle_x)
    rot_matrix_y = rotation_matrix_y(angle_y)
    rot_matrix_z = rotation_matrix_z(angle_z)
    rot_matrix = rot_matrix_z @ rot_matrix_y @ rot_matrix_x
    trans_matrix = translation_matrix(current_pos[0], current_pos[1], 0)
    proj_matrix = create_isometric_projection_matrix()
    composite_matrix = trans_matrix @ proj_matrix @ rot_matrix
    transformed_shape = composite_matrix @ initial_parallelepiped
    def adjust_color_brightness(hex_color, factor):
        if len(hex_color) != 7: return hex_color
        rgb = [int(hex_color[i:i + 2], 16) for i in (1, 3, 5)]
        bright_rgb = [min(255, int(c * factor)) for c in rgb]
        return f'#{bright_rgb[0]:02x}{bright_rgb[1]:02x}{bright_rgb[2]:02x}'
    final_color = adjust_color_brightness(current_color, fade_factor)
    final_outline_color = adjust_color_brightness('#FFFFFF', fade_factor)
    for face in parallelepiped_faces:
        points = []
        for vertex_index in face:
            x = transformed_shape[0, vertex_index]
            y = HEIGHT - transformed_shape[1, vertex_index]
            points.extend([x, y])
        canvas.create_polygon(points, fill=final_color, outline=final_outline_color)
    step += 1
    root.after(16, animate)
animate()
root.mainloop()