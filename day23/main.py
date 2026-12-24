import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
score = Scoreboard()
car_manger = CarManager()

screen.listen()
screen.onkey(player.move, "Up")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manger.create_car()
    car_manger.move_cars()
    score.display_level()

    for car in car_manger.all_cars:
        if car.distance(player) < 20 :
            game_is_on = False
            score.game_over()

    if player.ycor() > 280 :
        player.goto(0, -280)
        score.increase_level()
        car_manger.increase_speed()

screen.exitonclick()