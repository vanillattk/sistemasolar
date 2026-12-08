import turtle
import math
import time
import random


screen = turtle.Screen()
screen.setup(1000, 1000)
screen.bgcolor("black")
screen.tracer(0)

def create_body(color, size):
    t = turtle.Turtle()
    t.shape("circle")
    t.color(color)
    t.shapesize(size)
    t.penup()
    return t

def draw_stars(amount):
    star_tool = turtle.Turtle()
    star_tool.hideturtle()
    star_tool.speed(0)
    star_tool.penup()
    star_tool.color("white")
    for _ in range(amount):
        x = random.randint(-500, 500)
        y = random.randint(-400, 400)
        star_tool.goto(x, y)
        star_tool.dot(random.randint(1, 3))

draw_stars(150)

sun = create_body("yellow", 3)

planets = [
    {"t": create_body("gray", 0.4),   "d": 70,  "v": 0.008, "a": 0}, 
    {"t": create_body("orange", 0.7), "d": 110, "v": 0.006, "a": 1.5},
    {"t": create_body("deep sky blue", 1.0), "d": 160, "v": 0.004, "a": 3},
    {"t": create_body("red", 0.7),    "d": 210, "v": 0.003, "a": 4.5},
    {"t": create_body("peru", 1.8),   "d": 300, "v": 0.001, "a": 0.5},
]

moon = create_body("white", 0.3)

while True:
    for p in planets:
        p["a"] += p["v"]
        x = p["d"] * math.cos(p["a"])
        y = p["d"] * math.sin(p["a"])
        p["t"].goto(x, y)
        

        if p["d"] == 160:
            m_a = p["a"] * 5
            moon.goto(x + 25 * math.cos(m_a), y + 25 * math.sin(m_a))

    screen.update()
    time.sleep(0.01)
