import pgzrun
import random
TITLE = "Flappy ball"

WIDTH = 600

HEIGHT = 500
r = random.randint(0,255)
g = random.randint(0,255)
b = random.randint(0,255)
CLR = r,g,b
GRAVITY = 2000.0
#PIXEL PER SECOND
class Ball:
    def __init__(self,initialx,initialy):
        self.x = initialx
        self.y = initialy
        self.vx = 200
        self.vy = 0
        self.radius = 40
    def draw(self):
        pos = (self.x,self.y)
        screen.draw.filled_circle(pos, self.radius, CLR)
ball1 = Ball(50,200)
def draw():
    screen.clear()
    ball1.draw()

def update(dt):
    uy = ball1.vy
    ball1.vy +=GRAVITY*dt
    ball1.y +=(uy+ball1.vy)*0.5*dt
    #constant acceleration formula 
    if ball1.y>HEIGHT-ball1.radius:
        ball1.y = HEIGHT-ball1.radius
        #inelastic collision
        ball1.vy = -ball1.vy*0.9
    ball1.x += ball1.vx*dt
    if ball1.x>WIDTH-ball1.radius or ball1.x<ball1.radius:
        ball1.x = ball1.radius
        ball1.vx = -ball1.vx

def on_key_down(key):
    if key == keys.SPACE:
        ball1.vy = -500
    

pgzrun.go()