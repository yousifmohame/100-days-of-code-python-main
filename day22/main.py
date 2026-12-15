from turtle import Screen
from ball import Ball
from paddle import Paddle
from scoreboard import ScoreBoard
import time

screen = Screen()
screen.setup(1200,750)
screen.bgcolor("black")
screen.tracer(0)

ball = Ball()

r_player = Paddle((580, 0))
l_player = Paddle((-590, 0))
score = ScoreBoard()

screen.listen()
screen.onkey(r_player.up, "Up")
screen.onkey(r_player.down, "Down")

screen.onkey(l_player.up, "w")
screen.onkey(l_player.down, "s")

game_is_on = True

while game_is_on:
    time.sleep(0.09)
    score.display_result()

    ball.forward(10)

    # Wall collision
    if ball.ycor() > 340 or ball.ycor() < -340:
        ball.setheading(360 - ball.heading())

    # Right paddle collision
    if ball.distance(r_player) < 50:
        score.increase_score("right")
        ball.move("right")

    # Left paddle collision
    if ball.distance(l_player) < 50:
        score.increase_score("left")
        ball.move("left")

    if ball.xcor() > 600 or ball.xcor() < -600:
         game_is_on = False
         score.game_over()

    screen.update()

screen.exitonclick()