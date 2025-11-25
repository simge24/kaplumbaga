import turtle,random

ekran = turtle.Screen()
ekran.bgcolor("black")


def cokgen(kalinlik,kenar,renk):

    kalem=turtle.Turtle()
    kalem.pensize(kalinlik)
    kalem.color(renk)
    for i in range(kenar):
        for i  in range(kenar):
            kalem.speed(8)
            kalem.forward(120)
            kalem.right(360/kenar)
        kalem.right(360/kenar)
    turtle.done()

cokgen(23,6,"yellow")


