from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_len=0.6, stretch_wid=5)
        self.color("white")
        self.penup()
        self.goto(position)

    def up(self):
        if self.ycor() < 330:
            self.goto(x=self.xcor() ,y=(self.ycor()+20))

    def down(self):
            if self.ycor() > -330:
                self.goto(x=self.xcor() ,y=(self.ycor()-20))
