from turtle import Turtle, Screen
import random
from dask.dataframe.io.demo import names


is_race_on = False
screen = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title="Make your bet", prompt = "Which turtle will win the race? Enter a color: ")

colors = ["red", "orange", "black", "green", "blue", "purple"]
x = -230
y = [100, 60, 20, -20, -60, -100]
all_turtles = []
for paint in colors:
    turtle = Turtle(shape="turtle")
    turtle.color(paint)
    all_turtles.append(turtle)
for i in range(0, 6):
    all_turtles[i].penup()
    all_turtles[i].goto(x, y[i])

if user_bet:
    is_race_on = True
while is_race_on:
    # for i in range(6):
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"you've won! The {winning_color} is the winner!")
            else:
                print(f"you've lost! The {winning_color} is the winner!")
        else:
            is_race_on = True
        random_distance = random.randint(1,10)

        # all_turtles[i].forward(random_distance)
        turtle.forward(random_distance)



# tim = Turtle(shape="turtle")
# foggy = Turtle(shape="turtle")
# ymuu = Turtle(shape = "turtle")
# poppy = Turtle(shape = "turtle")
# tammy = Turtle(shape = "turtle")
# katty = Turtle(shape = "turtle")
#
# tim.goto(x=-230,y=-100)
# tim.goto(x=-230,y=+100)
#
# tim.penup()
#
#
screen.exitonclick()
