# Procvičování – více parametrů a funkce volající funkci (lekce 11)

Úlohy 1–5 řeš nejdřív **bez počítače**, jen v hlavě nebo na papíře. Teprve potom rozklikni řešení. Úlohy 6–8 programuj ve VS Code.

Podobné úlohy budou na začátku příští hodiny.

---

## Úloha 1

Co program vypíše?

```python
def obsah_obdelniku(sirka, vyska):
    obsah = sirka * vyska
    return obsah

print(obsah_obdelniku(3, 4))
a = 5
print(obsah_obdelniku(a, 2))
```

<details>
<summary>Řešení</summary>

```
12
10
```

Při prvním volání je `sirka = 3` a `vyska = 4`. Při druhém je `sirka = 5`, protože hodnota parametru může přijít i z proměnné, a `vyska = 2`.

</details>

---

## Úloha 2

Co program vypíše?

```python
def rozdil(vetsi, mensi):
    vysledek = vetsi - mensi
    return vysledek

print(rozdil(10, 3))
print(rozdil(3, 10))
```

<details>
<summary>Řešení</summary>

```
7
-7
```

Hodnoty se do parametrů přiřadí podle pořadí. Při druhém volání je `vetsi = 3` a `mensi = 10`, i když název parametru říká něco jiného.

</details>

---

## Úloha 3

Co program vypíše? Je výsledek správně?

```python
def cena_s_dph(cena_bez_dph, sazba_dph):
    dph = cena_bez_dph * sazba_dph / 100
    cena = cena_bez_dph + dph
    return cena

sazba_dph = 21
cena_bez_dph = 100
print(cena_s_dph(sazba_dph, cena_bez_dph))
```

<details>
<summary>Řešení</summary>

```
42.0
```

Výsledek je špatně, správně by bylo `121.0`. Hodnoty se do parametrů přiřadí podle pořadí, ne podle názvu proměnných při volání. Parametr `cena_bez_dph` dostane 21 a `sazba_dph` dostane 100. Python přitom nehlásí žádnou chybu.

Správné volání je `cena_s_dph(cena_bez_dph, sazba_dph)`.

</details>

---

## Úloha 4

Co program vypíše?

```python
def dvojnasobek(n):
    vysledek = n * 2
    return vysledek

def ctyrnasobek(n):
    dvakrat = dvojnasobek(n)
    ctyrikrat = dvojnasobek(dvakrat)
    return ctyrikrat

print(ctyrnasobek(3))
```

<details>
<summary>Řešení</summary>

```
12
```

Funkce `ctyrnasobek` volá dvakrát funkci `dvojnasobek`. Poprvé s hodnotou 3, vrátí se 6 a uloží do `dvakrat`. Podruhé s hodnotou 6, vrátí se 12 a uloží do `ctyrikrat`.

</details>

---

## Úloha 5

Program skončí chybou. Co stihne vypsat, na kterém řádku spadne a proč?

```python
def cena_s_dph(cena_bez_dph, sazba_dph):
    dph = cena_bez_dph * sazba_dph / 100
    cena = cena_bez_dph + dph
    print(cena)

def cena_za_kusy(cena_bez_dph, pocet):
    za_kus = cena_s_dph(cena_bez_dph, 21)
    celkem = za_kus * pocet
    return celkem

print(cena_za_kusy(100, 3))
```

<details>
<summary>Řešení</summary>

Stihne vypsat `121.0`. To vypíše `print` uvnitř funkce `cena_s_dph`.

Spadne na řádku `celkem = za_kus * pocet`:

```
TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
```

Funkce `cena_s_dph` nemá `return`, takže vrací `None`, a to se uloží do `za_kus`. `None` násobit nejde. Oprava: místo `print(cena)` napsat `return cena`.

</details>

---

## Úloha 6

Napiš funkci `prumer(a, b)`, která vrátí průměr dvou čísel. Mezivýsledky ukládej do pomocných proměnných, funkce nesmí obsahovat `print`. Vyzkoušej: průměr 1 a 2 je 1.5, průměr 2 a 4 je 3.0.

<details>
<summary>Řešení</summary>

```python
def prumer(a, b):
    soucet = a + b
    vysledek = soucet / 2
    return vysledek

print(prumer(1, 2))  # 1.5
print(prumer(2, 4))  # 3.0
```

</details>

---

## Úloha 7

Napiš dvě funkce:

- `obsah_obdelniku(sirka, vyska)` vrátí obsah obdélníku,
- `cena_podlahy(sirka, vyska, cena_za_m2)` vrátí cenu podlahy do obdélníkového pokoje. Obsah nepočítej znovu, použij funkci `obsah_obdelniku`.

Funkce nesmí obsahovat `print`. Vyzkoušej: pokoj 4 × 3 m, podlaha za 500 Kč/m² stojí 6000 Kč.

<details>
<summary>Řešení</summary>

```python
def obsah_obdelniku(sirka, vyska):
    obsah = sirka * vyska
    return obsah

def cena_podlahy(sirka, vyska, cena_za_m2):
    obsah = obsah_obdelniku(sirka, vyska)
    cena = obsah * cena_za_m2
    return cena

print(cena_podlahy(4, 3, 500))  # 6000
```

</details>

---

## Úloha 8

Pomocí funkcí z úlohy 7 spočítej: podlahu za 500 Kč/m² dáváš do pokoje 4 × 3 m a do předsíně 2 × 1.5 m. Kolik zaplatíš celkem? Kolik ti zbyde z 10 000 Kč? Funkce neměň.

<details>
<summary>Řešení</summary>

```python
def obsah_obdelniku(sirka, vyska):
    obsah = sirka * vyska
    return obsah

def cena_podlahy(sirka, vyska, cena_za_m2):
    obsah = obsah_obdelniku(sirka, vyska)
    cena = obsah * cena_za_m2
    return cena

pokoj = cena_podlahy(4, 3, 500)
predsin = cena_podlahy(2, 1.5, 500)
celkem = pokoj + predsin
print(celkem)          # 7500.0
print(10000 - celkem)  # 2500.0
```

Návratové hodnoty ukládáme do proměnných a počítáme s nimi dál.

</details>
