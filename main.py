# maak klasse met ballen op random posities
import turtle
import random

t = turtle.Turtle()
s = turtle.Screen()
t.speed(0)

class Ballen:
    def __init__(self, breedte, randX, randY):
        self.breedte = breedte
        self.randX = randX
        self.randY = randY

    def teken(self):
        t.penup()
        t.goto(self.randX, self.randY)
        t.pendown()
        for rounds in range(20):
            t.forward(self.breedte)
            t.right(self.breedte ** 2)
        t.penup()

# maak 1000 willekeurige ballen
for i in range(1000):
    breedte = random.randint(0, 30)
    randX = random.randint(-200, 200)
    randY = random.randint(-200, 200)
    bal1 = Ballen(breedte, randX, randY)
    bal1.teken()

s.exitonclick()