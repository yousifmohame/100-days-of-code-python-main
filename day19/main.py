from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(height=600, width=600)
user_bet = screen.textinput(title="Make your bet", prompt="which turtle will win the race? Enter a color: ")
colors = ["purple", "blue", "red", "yellow", "orange", "green"]
turtles = []

degre = 245
for turtle_index in range(0, 6):
    newtir= Turtle(shape="turtle")
    newtir.color(colors[turtle_index])
    newtir.penup()
    newtir.goto(-245, degre)
    turtles.append(newtir)
    degre -= 100

if user_bet:
    is_race_on = True


while is_race_on:
    for tur in turtles:
        if tur.xcor() > 280:
            is_race_on = False
            winnig_color = tur.pencolor()
            if winnig_color == user_bet:
                print(f"You've won! The {winnig_color} turtle is the winner!")
            else:
                print(f"You've lost! the {winnig_color} turtle is the winner!")
        else:
            random_forward = random.randint(0 , 10)
            tur.forward(random_forward)


# def clear_screen():
#     tim.home()
#     tim.clear()

# def move_forward():
#     tim.forward(10)

# def move_backward():
#     tim.forward(-10)

# def counter_clockwise():
#     tim.left(10)

# def clockwise():
#     tim.right(10)

# screen.listen()
# screen.onkey(key="c", fun=clear_screen)
# screen.onkey(key="w", fun=move_forward)
# screen.onkey(key="s", fun=move_backward)
# screen.onkey(key="a", fun=counter_clockwise)
# screen.onkey(key="d", fun=clockwise)



screen.exitonclick()