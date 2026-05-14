from turtle import *
import time
import math
import random

height = 500 #int(input("Введите высоту флага:"))
r_small = height / 20
t = Turtle()
t.speed(0)
t.hideturtle()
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
    t.penup()


    alpha = 20
    deg, x, y = arrow_position

    def rotate(x, y, deg):
        rad = math.radians(deg-180)
        cos_t = math.cos(rad)
        sin_t = math.sin(rad)
        return x * cos_t - y * sin_t, x * sin_t + y * cos_t
    #t.color('red')
    t.goto(arrow_position[1:])
    t.setheading(arrow_position[0]-270)
    t.forward(r_small)
    x_y_center = t.position()



    xA, yA = arrow_position[1:]
    xB = -r_small * math.sin(math.radians(alpha))#+ arrow_position[1]
    yB = -r_small * math.cos(math.radians(alpha)) #+ arrow_position[2]/2
    xC = r_small * math.sin(math.radians(alpha)) #+ arrow_position[1]
    yC = yB
    #xA, yA = rotate(xA, yA, deg)
    xB, yB = rotate(xB, yB, deg)
    xC, yC = rotate(xC, yC, deg)


    t.speed(0)
    t.penup()
   # time.sleep(3)
    t.goto(xA, yA)
    t.pendown()
    t.begin_fill()
   # time.sleep(3)
    t.goto(xB+ x_y_center[0], yB + x_y_center[1])
    #time.sleep(3)
    t.goto(xC+ x_y_center[0], yC + x_y_center[1])
   # time.sleep(3)
    t.goto(xA, yA)
    t.end_fill()
#    print(xA,yA,xB,yB,xC,yC)
    return x_y_center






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
#t.dot(5,'red')
arrows_position = []
t.penup()
for i in 140, 180, 220, 40, 0, -40:
    t.setheading(0)  
    t.goto(0,-(height)/2 + r_small)
    #t.pendown()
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
    t.penup()
    t.setheading(87)
    t.goto(arrows_position[i][1:])
    pike_center = arrow(arrows_position[i])
    t.penup()
    t.goto(pike_center)  
    t.pendown()
    t.pensize(height/100)
    #t.forward(r_small*4)
    t.goto(arrows_position[5-i][1:])
    
    #print(arrows_position[i][0],arrows_position[i-1][0])
    t.pensize(3 * height/100)



    t.goto(arrows_position[5-i][1:])    
    t.setheading(arrows_position[5-i][0]-270)
    t.forward(r_small*2)
    t.goto(arrows_position[5-i][1:])
    t.dot(4*height/100, 'green')
    t.pensize(1)

'''140 -40
180 0
220 40
0 5-1
1 4-2
2 3-3'''

t.penup()


#stars draw
t.speed(0)
for star_position in random.sample(stars_position, len(stars_position)):
    t.setheading(180) 
    t.goto(star_position[0], star_position[1] + r_small)

    #t.pendown()
    #t.circle(height/20)
    #t.penup()


    #t.goto(star_position[0]+height/70 ,star_position[1]+height/100)
    t.setheading(252)
    

    #t.pendown()
    star()
    
    #t.penup()
'''
t.goto(0,-(height)/2 + height/10)
t.setheading(0)
t.circle(11* height / 40 - r_small) #small circle
'''





t.penup()


t.goto(-height/2,-height/2)
#t.dot(5, 'red')
#стрелы

screen.exitonclick()
#print(arrows_position)
