from turtle import Screen
import time
from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 750
WALL_Y = 355
PADDLE_X = 570
WINNING_SCORE = 5

screen = Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

ball = Ball()
r_paddle = Paddle((PADDLE_X, 0))
l_paddle = Paddle((-PADDLE_X, 0))
scoreboard = Scoreboard()

screen.listen()
screen.onkey(r_paddle.move_up, "Up")
screen.onkey(r_paddle.move_down, "Down")
screen.onkey(l_paddle.move_up, "w")
screen.onkey(l_paddle.move_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # ارتداد الجدران (فحص اتجاه الحركة يمنع الالتصاق بالجدار)
    if (ball.ycor() > WALL_Y and ball.y_move > 0) or (
        ball.ycor() < -WALL_Y and ball.y_move < 0
    ):
        ball.bounce_y()

    # ارتداد المضرب الأيمن والأيسر (متماثل ومحصن ضد الارتداد المزدوج)
    hit_right = (
        ball.x_move > 0
        and ball.distance(r_paddle) < 55
        and 545 < ball.xcor() < PADDLE_X
    )
    hit_left = (
        ball.x_move < 0
        and ball.distance(l_paddle) < 55
        and -PADDLE_X < ball.xcor() < -545
    )
    if hit_right or hit_left:
        ball.bounce_x()

    # تسجيل الأهداف وإعادة الإرسال
    if ball.xcor() > SCREEN_WIDTH // 2:
        scoreboard.increase_score("left")
        ball.reset_position()
    elif ball.xcor() < -(SCREEN_WIDTH // 2):
        scoreboard.increase_score("right")
        ball.reset_position()

    # التحقق من الفوز
    if scoreboard.l_score == WINNING_SCORE:
        game_is_on = False
        scoreboard.game_over("Left Player")
        screen.update()
    elif scoreboard.r_score == WINNING_SCORE:
        game_is_on = False
        scoreboard.game_over("Right Player")
        screen.update()

screen.exitonclick()