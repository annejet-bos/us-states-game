from turtle import Turtle


class State(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.color('black')


    def update_score(self):
        self.score += 1


    def name(self, state_name, x, y):
        new_x = x
        new_y = y
        self.goto(new_x, new_y)
        self.write(f"{state_name}", align='center', font=('Arial', 10, 'normal'))