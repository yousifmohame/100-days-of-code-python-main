from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(0, 330)
        self.color("white")
        self.r_score = 0
        self.l_score = 0

    def display_result(self):
        self.clear()
        self.write(f" {self.l_score} : {self.r_score} ",align="center", font=("Arial", 45, "normal"))

    def increase_score(self, player):
        if player == "left":
            self.l_score += 1
        elif player == "right":
            self.r_score +=1

    def game_over(self):
        self.goto(0,0)
        self.write(f"Game Over",align="center", font=("Arial", 45, "normal"))