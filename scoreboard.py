from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Arial", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.highscore = 0
        self.penup()
        self.goto(0,270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.highscore}", align=ALIGNMENT, font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("Game Over", align=ALIGNMENT, font=FONT)
        self.update_scoreboard()

    def increace_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()


    def reset(self):
        self.goto(0.0)
        if self.score > self.highscore:
            self.highscore = self.score
        self.update_scoreboard()