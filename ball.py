from turtle import Turtle

class ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.shapesize(stretch_wid=1,stretch_len=1)
        self.color("white")
        self.penup()
        self.goto(0,0)
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    # move the ball
    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x,new_y)

    # bounces the ball whenever it hits the upper wall or lower wall
    def bounce_y(self):
        self.y_move *= -1

    # bounces ball whenever it hits right paddle or left paddle
    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.9
    
    # reset ball position to center of screen
    def reset_position(self):
        self.goto(0,0)
        self.move_speed = 0.1
        self.bounce_x()