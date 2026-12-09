# Lekce 8: vlastní funkce

from turtle import *


def pyramida():
    schodu = 5
    velikost_schodu = 10

    for i in range(schodu):
        left(90)
        forward(velikost_schodu)
        right(90)
        forward(velikost_schodu)

    # vlajka na vrcholu: začíná i končí na vrcholu, želva míří doprava
    left(90)
    forward(30)
    right(90)
    forward(15)
    right(90)
    forward(10)
    right(90)
    forward(15)
    left(90)
    forward(20)
    left(90)

    for i in range(schodu):
        right(90)
        forward(velikost_schodu)
        left(90)
        forward(velikost_schodu)


speed(0)

# vlajku jsme přidali na jedno místo do těla funkce a mají ji všechny pyramidy
pyramida()
pyramida()
pyramida()

done()
