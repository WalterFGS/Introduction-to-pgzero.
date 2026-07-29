import pgzrun

def draw():
    screen.clear()
    screen.fill("black")
    screen.draw.line((100, 200), (100, 400), color = "red")
    screen.draw.line((100, 200), (200, 400), color = "red")
    screen.draw.line((100, 400), (200, 400), color = "red")
    screen.draw.circle((300, 300), 50, color = "red")
    screen.draw.filled_circle((300, 300), 49, color = "blue")
    screen.draw.rect(Rect((500, 200), (100, 200)), color = "orange")
    screen.draw.rect(Rect((500, 300), (100, 100)), color = "orange")
pgzrun.go()