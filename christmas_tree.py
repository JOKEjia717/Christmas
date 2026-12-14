# -*- coding: utf-8 -*-
"""抖音同款电子圣诞树：粒子树冠 + 闪烁彩灯 + 顶部金星 + 飘雪 + 礼物 + 祝福语"""
import turtle
import random
import math
import time

WIDTH, HEIGHT = 800, 720

screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("#0a1030")
screen.title("Merry Christmas")
screen.tracer(0)

static = turtle.Turtle(visible=False)
static.speed(0)
static.penup()

anim = turtle.Turtle(visible=False)
anim.speed(0)
anim.penup()

# ---------- 树的几何形状：顶点 (0, 235)，底边 y=-130，半宽 175 ----------
APEX_Y, BASE_Y, HALF_W = 235, -130, 175


def tree_half_width(y):
    return (APEX_Y - y) / (APEX_Y - BASE_Y) * HALF_W


def rand_point_in_tree(margin=12):
    while True:
        y = random.uniform(BASE_Y + 8, APEX_Y - 25)
        half = tree_half_width(y) - margin
        if half <= 0:
            continue
        x = random.uniform(-half, half)
        return x, y


def dot(t, x, y, size, color):
    t.goto(x, y)
    t.dot(size, color)


def rect(t, x1, y1, x2, y2, color):
    t.goto(x1, y1)
    t.pencolor(color)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    for x, y in ((x2, y1), (x2, y2), (x1, y2), (x1, y1)):
        t.goto(x, y)
    t.end_fill()
    t.penup()


def star(t, cx, cy, radius, color):
    t.goto(cx, cy + radius)
    t.pencolor(color)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    for i in range(5):
        angle = math.pi / 2 + i * 2 * math.pi / 5
        t.goto(cx + radius * math.cos(angle), cy + radius * math.sin(angle))
        angle += math.pi / 5
        t.goto(cx + radius * 0.4 * math.cos(angle), cy + radius * 0.4 * math.sin(angle))
    t.goto(cx, cy + radius)
    t.end_fill()
    t.penup()


# ---------- 静态部分：树冠粒子、树干、雪地、礼物、星星、文字 ----------
GREENS = ["#0b6e2f", "#12813a", "#1d9e4b", "#0f5c28", "#27b356", "#095222"]
for _ in range(4200):
    x, y = rand_point_in_tree(margin=0)
    dot(static, x, y, random.randint(3, 7), random.choice(GREENS))

rect(static, -26, -185, 26, -125, "#6b3f1d")          # 树干
rect(static, -WIDTH / 2, -230, WIDTH / 2, -185, "#eef4fb")  # 雪地

# 礼物盒
for gx, gy, w, h, box_color, ribbon in (
    (-150, -185, 70, 55, "#d64545", "#ffd700"),
    (95, -185, 60, 45, "#3f6fd8", "#ffffff"),
    (165, -185, 45, 35, "#9b59b6", "#ffd700"),
):
    rect(static, gx, gy, gx + w, gy + h, box_color)
    rect(static, gx + w / 2 - 5, gy, gx + w / 2 + 5, gy + h, ribbon)
    rect(static, gx, gy + h - 10, gx + w, gy + h, ribbon)

star(static, 0, 262, 34, "#8a6d1a")   # 星星光晕
star(static, 0, 262, 26, "#ffd700")

static.goto(0, -285)
static.pencolor("#ffd700")
static.write("Merry Christmas", align="center", font=("Arial", 30, "bold"))
static.goto(0, -325)
static.pencolor("#ffffff")
static.write("圣诞快乐 · 愿所有美好如期而至", align="center", font=("PingFang SC", 16, "normal"))

# ---------- 动态部分：彩灯 + 雪花 ----------
LIGHT_COLORS = ["#ff4d4d", "#ffd700", "#4dd2ff", "#ff8c1a", "#ff6ec7", "#7CFC00", "#ffffff"]
lights = []
for _ in range(70):
    x, y = rand_point_in_tree()
    lights.append([x, y, random.choice(LIGHT_COLORS), random.random()])

snow = []
for _ in range(90):
    snow.append([
        random.uniform(-WIDTH / 2, WIDTH / 2),
        random.uniform(-HEIGHT / 2, HEIGHT / 2),
        random.uniform(1.2, 3.2),          # 下落速度
        random.randint(2, 5),              # 大小
        random.uniform(0, math.pi * 2),    # 摇摆相位
    ])

screen.update()

frame = 0
try:
    while True:
        anim.clear()
        # 彩灯：偶尔换色 / 熄灭，产生闪烁感
        for light in lights:
            x, y, color, phase = light
            if random.random() < 0.06:
                light[2] = random.choice(LIGHT_COLORS)
            brightness = 0.5 + 0.5 * math.sin(frame * 0.15 + phase * 10)
            size = 6 if brightness > 0.35 else 3
            dot(anim, x, y, size, light[2] if brightness > 0.35 else "#0f5c28")
        # 星星一闪一闪
        if frame % 20 < 10:
            dot(anim, 0, 262, 12, "#fff6c0")
        # 飘雪
        for flake in snow:
            flake[1] -= flake[2]
            flake[4] += 0.03
            flake[0] += math.sin(flake[4]) * 0.6
            if flake[1] < -HEIGHT / 2:
                flake[1] = HEIGHT / 2
                flake[0] = random.uniform(-WIDTH / 2, WIDTH / 2)
            dot(anim, flake[0], flake[1], flake[3], "#ffffff")
        screen.update()
        frame += 1
        time.sleep(0.03)
except turtle.Terminator:
    pass