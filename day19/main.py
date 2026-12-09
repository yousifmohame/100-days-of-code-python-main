from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

def clear_screen():
    tim.home()
    tim.clear()

def move_forward():
    tim.forward(10)

def move_backward():
    tim.forward(-10)

def counter_clockwise():
    tim.left(10)

def clockwise():
    tim.right(10)

screen.listen()
screen.onkey(key="c", fun=clear_screen)
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="a", fun=counter_clockwise)
screen.onkey(key="d", fun=clockwise)



screen.exitonclick()