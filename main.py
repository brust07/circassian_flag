from turtle import *
import time
import math


height = 297 #int(input("Введите высоту флага:"))
t = Turtle()
t.speed(0)

screen = Screen()
screen.setup(height * 2, height + 40)
screen.bgcolor('green')

stars_position = []

t.penup()              
t.goto(-(height * 2)/2, (height)/2)      
t.pendown()
t.color('yellow')
for _ in range(2):
    t.forward(2 * height)
    t.right(90)
    t.forward(height)
    t.right(90)




def star(r=height/20):
    a = r * 10 / (50 + 10 * 5**0.5)**0.5
    b = a / ((1 + 5 ** 0.5)/2)

    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    t.color('yellow')
    for step in range(5):
        t.forward(b)     
        t.right(72)       
        t.forward(b)     
        t.left(144) 
    t.end_fill()
    t.penup()



t.speed(0)
for i in range(9):
    t.penup()
    t.goto(0,-(height)/2 + height/10)
    t.setheading(162 - i * 18)
    t.forward(8 * height / 10)

    stars_position.append(t.position())

stars_position.append((stars_position[5][0], height/2 - (3 * height /10)))
stars_position.append((stars_position[3][0], height/2 - (3 * height /10))) #300/2 - 300*3/10
stars_position.append((stars_position[4][0], height/2 - (3 * height /10)))
t.speed(0)
for star_position in stars_position:
    t.setheading(180) 
    t.goto(star_position[0], star_position[1] + height/20)

    #t.pendown()
    #t.circle(height/20)
    #t.penup()


    #t.goto(star_position[0]+height/70 ,star_position[1]+height/100)
    t.setheading(252)
    

    #t.pendown()
    star()
    
    t.penup()

t.goto(0,0)
t.setheading(0)  

    

screen.exitonclick()
print(stars_position)
