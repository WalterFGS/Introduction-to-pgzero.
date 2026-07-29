import pgzrun
import random
WIDTH = 500
HEIGHT = 500
message = ""
points = 0
alien_image = Actor("alien")
# Actor loads the image
def draw():
    screen.clear()
    screen.fill("orange")
    alien_image.draw() # displays the alien image on the output screen
    screen.draw.text(message, (100, 100), color="blue", fontsize = 40)
    screen.draw.text("points : " + str(points), (10, 10), color="red", fontsize  =50)
def on_mouse_down(pos):
    global message, points
    if alien_image.collidepoint(pos):
        points += 1
        print(points)
        alien_image.x = random.randint(0, WIDTH)
        alien_image.y = random.randint(0, HEIGHT)
        message = "Good Shot!"
    else:
        message = "You missed!"

pgzrun.go()