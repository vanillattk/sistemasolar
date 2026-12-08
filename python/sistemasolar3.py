import turtle
import math
import time
import random


screen = turtle.Screen()
screen.setup(1000, 1000)
screen.bgcolor("black")
screen.tracer(0)

def create_body(color, size, shape="circle"):
    t = turtle.Turtle()
    t.shape(shape)
    t.color(color)
    t.shapesize(size)
    t.penup()
    return t


stars = []
for _ in range(100):
    s = create_body("white", random.uniform(0.05, 0.15))
    s.goto(random.randint(-500, 500), random.randint(-500, 500))
    stars.append(s)


sun = create_body("yellow", 3)
moon = create_body("white", 0.3)

planets = [
    {"t": create_body("gray", 0.4),   "d": 70,  "v": 0.008, "a": 0}, 
    {"t": create_body("orange", 0.7), "d": 110, "v": 0.006, "a": 1.5},
    {"t": create_body("deep sky blue", 1.0), "d": 160, "v": 0.004, "a": 3},
    {"t": create_body("red", 0.7),    "d": 210, "v": 0.003, "a": 4.5},
    {"t": create_body("peru", 1.8),   "d": 300, "v": 0.001, "a": 0.5},
]


while True:
    
    for s in stars:
        if random.random() < 0.05: 
            s.color(random.choice(["white", "gray", "black"]))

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
