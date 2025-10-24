from turtle import Turtle, Screen
from paddle import paddle
from ball import ball
from Scoreboard import Scoreboard
import time

screen = Screen()

# creating screen
screen.setup(800, 600)
screen.title("Pong Game")
screen.bgcolor("black")
screen.tracer(0)


# creating left and right paddle
r_paddle = paddle((350,0))
l_paddle = paddle((-350,0))

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "W")
screen.onkey(l_paddle.go_down, "S")

# creating a ball
ball = ball()

# creating scoreboard 
scoreboard = Scoreboard()

game_is_on = True

while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    
    # detect collision with paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    # detect when right paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.left_points()
    
    # detect when left paddle misses
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.right_points()


screen.exitonclick()