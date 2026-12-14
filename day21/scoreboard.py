from turtle import Turtle
ALLIGMENT = "center"
FONT = ('Arial', 22, 'normal')

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(0, 270)
        self.showscore()

    def showscore(self):
        self.write(f"Score : {self.score}", align=ALLIGMENT, font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write("Game Over", align=ALLIGMENT, font=FONT)
    
    def addscore(self):
        self.score += 1
        self.clear()
        self.showscore()