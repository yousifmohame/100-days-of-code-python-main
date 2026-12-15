from turtle import Turtle
import random


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.shapesize(stretch_len=0.7, stretch_wid=0.7)
        self.color("white")
        self.penup()
        
    def move(self, pos):
        if pos == "right":
            self.setheading(random.randint(160, 200))
        elif pos == "left":
            self.setheading(random.randint(-30, 30))
