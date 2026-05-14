from turtle import *
import time
import math


height = 600 #int(input("Введите высоту флага:"))
r_small = height / 20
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




def star(r=r_small):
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


def arrow(arrow_position):
    alpha = 20
    xA, yA = arrow_position[1:]
    xB = -r_small * math.sin(math.radians(alpha))+ arrow_position[1]
    yB = -r_small * math.cos(math.radians(alpha)) + arrow_position[2]/2
    xC = r_small * math.sin(math.radians(alpha)) + arrow_position[1]
    yC = yB
    t.speed(1)
    t.penup()
   # time.sleep(3)
    t.goto(xA, yA)
    t.pendown()
    t.begin_fill()
   # time.sleep(3)
    t.goto(xB, yB)
    #time.sleep(3)
    t.goto(xC, yC)
   # time.sleep(3)
    t.goto(xA, yA)
    t.end_fill()
    print(xA,yA,xB,yB,xC,yC)






#stars pos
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
t.goto(0,-(height)/2 + r_small)
t.dot(5,'red')
arrows_position = []
for i in 140, 180, 220, 40, -40:
    t.setheading(0)  
    t.goto(0,-(height)/2 + r_small)
    t.pendown()
    t.circle(r_small)
    t.setheading(270)
    #t.forward(-(height)/2 + 11* height / 80)
    t.setheading(0)

    t.circle(11* height / 40, i) #big circle
    arrows_position.append((i, *t.position()))

    t.goto(arrows_position[-1][1:])
    t.setheading(i)
    t.circle(r_small) 


#arrow draw
for i in 0,1,2:
    t.setheading(87)
    t.goto(arrows_position[i][1:])
    arrow(arrows_position[i])



t.penup()


#stars draw
t.speed(0)
for star_position in stars_position:
    t.setheading(180) 
    t.goto(star_position[0], star_position[1] + r_small)

    #t.pendown()
    #t.circle(height/20)
    #t.penup()


    #t.goto(star_position[0]+height/70 ,star_position[1]+height/100)
    t.setheading(252)
    

    #t.pendown()
    #star()
    
    #t.penup()
'''
t.goto(0,-(height)/2 + height/10)
t.setheading(0)
t.circle(11* height / 40 - r_small) #small circle
'''





t.penup()


t.goto(0,0)
t.dot(5, 'red')
#стрелы

screen.exitonclick()
print(arrows_position)
