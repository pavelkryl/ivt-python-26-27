def vypocitej_cenu_s_dph(cena_bez_dph, sazba_dph):
    """
    Vrátí cenu včetně DPH.
    Sazba DPH je v procentech, například 21.
    """
    dph = cena_bez_dph * sazba_dph / 100
    cena = cena_bez_dph + dph
    return cena


def vypocitej_vyslednou_cenu(cena_bez_dph, sazba_dph, sleva_procent):
    """
    Vrátí cenu po slevě včetně DPH.
    Sazba DPH i sleva jsou v procentech.
    """
    sleva = cena_bez_dph * sleva_procent / 100
    zlevnena = cena_bez_dph - sleva
    cena = vypocitej_cenu_s_dph(zlevnena, sazba_dph)
    return cena


print(vypocitej_cenu_s_dph(250, 25))  # 312.5
print(vypocitej_cenu_s_dph(250, 21))  # 302.5

print(vypocitej_vyslednou_cenu(1000, 21, 20))  # 968.0
