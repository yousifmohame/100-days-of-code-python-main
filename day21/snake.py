from turtle import Turtle


STARTING_POSTION = [(0,0), (-20,0), (-40,0)]
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for postion in STARTING_POSTION:
            self.add_segment(postion)
            

    def add_segment(self, postion):
        timmy = Turtle("square")
        timmy.color("white")
        timmy.penup()
        timmy.goto(postion)
        self.segments.append(timmy)

    def extend(self):
        self.add_segment(self.segments[-1].position())

        
    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(20)

    def up(self):
        if self.head.heading() != DOWN :
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP :
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT :
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT :
            self.head.setheading(RIGHT)
