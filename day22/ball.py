from turtle import Turtle
import random

INITIAL_SPEED = 0.05
MIN_SPEED = 0.015


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.shapesize(stretch_wid=0.7, stretch_len=0.7)
        self.color("white")
        self.penup()
        self.x_move = 10
        self.y_move = random.choice([-10, 10])
        self.move_speed = INITIAL_SPEED

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        # تسريع تدريجي مع كل ضربة بحد أقصى آمن للسرعة
        self.move_speed = max(self.move_speed * 0.9, MIN_SPEED)

    def reset_position(self):
        self.goto(0, 0)
        self.move_speed = INITIAL_SPEED
        self.x_move *= -1
        self.y_move = random.choice([-10, 10])