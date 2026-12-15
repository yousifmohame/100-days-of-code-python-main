from turtle import Turtle

FONT = ("Arial", 40, "normal")
ALIGNMENT = "center"


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(0, 290)
        self.l_score = 0
        self.r_score = 0
        self.update_display()

    def update_display(self):
        self.clear()
        self.write(f"{self.l_score} : {self.r_score}", align=ALIGNMENT, font=FONT)

    def increase_score(self, player):
        if player == "left":
            self.l_score += 1
        elif player == "right":
            self.r_score += 1
        self.update_display()

    def game_over(self, winner):
        self.goto(0, 0)
        self.write(f"Game Over — {winner} Wins!", align=ALIGNMENT, font=FONT)