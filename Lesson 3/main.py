import pgzrun
import random 

TITLE = "Alien Game"

HEIGHT = 400
WIDTH= 400

message = "Game starts"

#Actor- in built Object
alien=Actor('alien')

#x and y position
alien.pos=50,50

def draw():
    screen.clear()
    screen.fill("blue")
    alien.draw()
    screen.draw.text(message,center=(200,20), fontsize=30, color="black")

def place_alien():
    alien.x=random.randint(50,350)
    alien.y=random.randint(50,350)


#on_mouse_down - in built function which gets triggered, when you click on the game screen

def on_mouse_down(pos):
    print("hi")
    global message
    #collidepoint - inbuilt function - checks collision between mouse pointer and actor
    if alien.collidepoint(pos):
        message="Good Shot!"
        place_alien()
    else:
        message="Try again"
        









place_alien()
pgzrun.go()

