import turtle
t = turtle.Turtle()
t.shape('turtle')
t.speed(10000)

def tri(c,x,y,z,r,p):
    t.penup()
    t.color(c)
    t.goto(x,y)
    t.seth(0)
    t.pendown()
    t.forward(z)
    t.left(120)
    t.forward(r)
    t.left(120)
    t.forward(p)
    
def squ(c,x,y,z,r):
    t.penup()
    t.color(c)
    t.goto(x,y)
    t.seth(0)
    t.pendown()
    t.forward(z)
    t.left(90)
    t.forward(r)
    t.left(90)
    t.forward(z)
    t.left(90)
    t.forward(r)
    
def cir(c,x,y,r):
    t.penup()
    t.color(c)
    t.goto(x,y)

    t.pendown()
    t.circle(r)
    
def star(x,y,z):
    t.penup()
    t.color('yellow')
    t.goto(x,y)
    t.seth(0)
    t.pendown()
    t.forward(z)
    t.left(144)
    t.forward(z)
    t.left(144)
    t.forward(z)
    t.left(144)
    t.forward(z)
    t.left(144)
    t.forward(z)
    
t.begin_fill()
squ('brown',0,0,50,100)
t.end_fill()

t.begin_fill()
tri('green',-50,100,160,160,160)
t.end_fill()

t.begin_fill()
tri('green',-50,180,160,160,160)
t.end_fill()

t.begin_fill()
squ('brown',-500,0,50,100)
t.end_fill()

t.begin_fill()
tri('green',-550,100,160,160,160)
t.end_fill()

t.begin_fill()
tri('green',-550,180,160,160,160)
t.end_fill()

t.begin_fill()
squ('brown',500,0,50,100)
t.end_fill()

t.begin_fill()
tri('green',450,100,160,160,160)
t.end_fill()

t.begin_fill()
tri('green',450,180,160,160,160)
t.end_fill()

#집1
t.begin_fill()
squ('red',-400,0,100,150)
t.end_fill()

t.begin_fill()
squ('white',-380,80,60,40)
t.end_fill()

t.begin_fill()
tri('grey',-400,150,100,100,100)
t.end_fill()

#집2
t.begin_fill()
squ('blue',-300,0,100,150)
t.end_fill()

t.begin_fill()
squ('white',-280,80,60,40)
t.end_fill()

t.begin_fill()
tri('orange',-300,150,100,100,100)
t.end_fill()

#집3
t.begin_fill()
squ('yellow',-200,0,100,150)
t.end_fill()

t.begin_fill()
squ('skyblue',-180,80,60,40)
t.end_fill()

t.begin_fill()
tri('pink',-200,150,100,100,100)
t.end_fill()

#도로
t.begin_fill()
squ('grey',-700,-300,1400,300)
t.end_fill()

t.begin_fill()
squ('white',-700,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',-580,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',-460,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',-340,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',-220,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',-100,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',20,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',140,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',260,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',380,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',500,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',620,-160,100,30)
t.end_fill()

t.begin_fill()
squ('white',740,-160,100,30)
t.end_fill()

t.begin_fill()
star(100,300,100)
t.end_fill()

t.begin_fill()
star(-300,300,100)
t.end_fill()

t.begin_fill()
star(650,300,100)
t.end_fill()

