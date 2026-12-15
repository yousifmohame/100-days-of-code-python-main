from turtle import Turtle

PADDLE_STEP = 25
Y_LIMIT = 315


class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=0.7)
        self.color("white")
        self.penup()
        self.goto(position)

    def move_up(self):
        if self.ycor() < Y_LIMIT:
            self.sety(self.ycor() + PADDLE_STEP)

    def move_down(self):
        if self.ycor() > -Y_LIMIT:
            self.sety(self.ycor() - PADDLE_STEP)