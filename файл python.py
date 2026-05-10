from turtle import *
t = Turtle()
t.shape('circle')
t.color('blue')
t.width(5)
def draw(x,y):
    t.goto(x,y)
t.ondrag(draw)
scr = t.getscreen()
def move(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()
scr.onscreenclick(move)
def catch(x,y):
    t.goto(x,y)
t.onclick(catch)
def stepright():
    t.goto(t.xcor() + 5, t.ycor())
    t.color('navy')
scr = t.getscreen()
scr.listen()
scr.onkey(stepright,'right')
def stepleft():
    t.goto(t.xcor() - 5, t.ycor())
    t.color('aqua')
scr = t.getscreen()
scr.listen()
scr.onkey(stepleft,'left')
def stepup():
    t.goto(t.xcor(), t.ycor()+5)
    t.color('red')
scr = t.getscreen()

scr.listen()
scr.onkey(stepup,'up')
def stepdown():
    t.goto(t.xcor(), t.ycor()- 5)
    t.color('orange')
scr = t.getscreen()
scr.listen()
scr.onkey(stepdown,'down')
def teal():
    t.color('teal')
scr.onkey(teal,'g')
def violet():
    t.color('violet')
scr.onkey(violet,'f')