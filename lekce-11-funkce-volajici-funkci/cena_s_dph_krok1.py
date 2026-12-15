def vypocitej_cenu_s_dph(cena_bez_dph):
    """
    Vrátí cenu včetně DPH 21 %.
    """
    dph = cena_bez_dph * 21 / 100
    cena = cena_bez_dph + dph
    return cena


def vypocitej_cenu_po_sleve_20_procent(cena):
    """
    Vrátí cenu po slevě 20 %.
    """
    sleva = cena * 20 / 100
    po_sleve = cena - sleva
    return po_sleve


print(vypocitej_cenu_s_dph(250))  # 302.5

jedno_tricko = vypocitej_cenu_s_dph(250)
tri_tricka = jedno_tricko * 3
print(tri_tricka)  # 907.5

print(vypocitej_cenu_po_sleve_20_procent(250))  # 200.0
