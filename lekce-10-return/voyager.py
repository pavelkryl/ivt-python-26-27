from scipy.constants import speed_of_light

def spocitej_cas_signalu(vzdalenost_km):
    rychlost_svetla = speed_of_light / 1000  # z m/s na km/s
    sekundy = vzdalenost_km / rychlost_svetla
    hodiny = sekundy / 3600
    return hodiny

voyager = spocitej_cas_signalu(25_900_000_000)
print(2 * voyager)  # signál tam a zpátky: vypíše asi 48 hodin
