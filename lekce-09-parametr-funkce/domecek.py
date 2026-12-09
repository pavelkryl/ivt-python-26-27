# Lekce 9: chování funkce, dokumentace a parametr funkce

from turtle import *


def domecek(sirka):
    """
    Nakreslí domeček se střechou, strana střechy je stejně dlouhá jako šířka.
    Začíná v levém dolním rohu, želva míří doprava.
    Skončí v pravém dolním rohu, želva míří doprava.
    """
    left(90)
    forward(100)
    right(30)
    forward(sirka)
    right(120)
    forward(sirka)
    right(30)
    forward(100)
    left(90)


# ulice: chodník kreslíme mimo funkci, mezi voláními
domecek(50)
forward(20)
domecek(100)
forward(20)
domecek(150)

done()
