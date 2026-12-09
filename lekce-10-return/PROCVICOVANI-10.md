# Procvičování – návratová hodnota a vedlejší efekt (lekce 10)

Úlohy řeš nejdřív **bez počítače**, jen v hlavě nebo na papíře. Teprve potom rozklikni řešení. Úlohy 5, 8 a 9 si můžeš na závěr vyzkoušet ve VS Code.

Podobné úlohy budou na začátku příští hodiny.

---

## Úloha 1

Co program vypíše?

```python
def dvojnasobek(n):
    vysledek = n * 2
    return vysledek

a = dvojnasobek(4)
b = dvojnasobek(a)
print(a)
print(b)
```

<details>
<summary>Řešení</summary>

```
8
16
```

Návratová hodnota prvního volání (8) se uloží do `a` a ve druhém volání se stane hodnotou parametru: `n = 8`.

</details>

---

## Úloha 2

Co program vypíše?

```python
def dvojnasobek(n):
    vysledek = n * 2
    print(vysledek)

a = dvojnasobek(4)
print(a)
```

<details>
<summary>Řešení</summary>

```
8
None
```

`8` vypíše `print` uvnitř funkce. Funkce ale nemá `return`, takže vrací `None`, a to se uloží do `a`.

</details>

---

## Úloha 3

Program je uložený v souboru a spouštíme ho ve VS Code. Co vypíše?

```python
def dvojnasobek(n):
    vysledek = n * 2
    return vysledek

dvojnasobek(4)
dvojnasobek(10)
```

<details>
<summary>Řešení</summary>

Nevypíše nic. Funkce obě hodnoty spočítá a vrátí, ale návratové hodnoty nikam neukládáme ani nevypisujeme, takže se zahodí.

Pozor: v interaktivním režimu (`python3` v terminálu) by se `8` a `20` objevily, protože interaktivní interpret vypisuje výsledky sám.

</details>

---

## Úloha 4

Program skončí chybou. Co stihne vypsat, na kterém řádku spadne a proč?

```python
def obvod_ctverce(strana):
    obvod = 4 * strana
    print(obvod)

plot = obvod_ctverce(10)
cena = plot * 150
print(cena)
```

<details>
<summary>Řešení</summary>

Nejdřív vypíše `40` (to je `print` uvnitř funkce). Pak spadne na řádku `cena = plot * 150`:

```
TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
```

Funkce nemá `return`, v `plot` je proto `None` a `None` se násobit nedá.

</details>

---

## Úloha 5

Oprav program z úlohy 4 tak, aby fungoval a funkce neměla vedlejší efekt. Co pak program vypíše?

<details>
<summary>Řešení</summary>

```python
def obvod_ctverce(strana):
    obvod = 4 * strana
    return obvod

plot = obvod_ctverce(10)
cena = plot * 150
print(cena)
```

Vypíše `6000`. `print` uvnitř funkce nahradil `return` a vypisuje se až mimo funkci.

</details>

---

## Úloha 6

Co program vypíše? Má funkce vedlejší efekt? Pokud ano, na kterém řádku?

```python
def trojnasobek(n):
    print("počítám")
    vysledek = n * 3
    return vysledek

x = trojnasobek(2)
y = trojnasobek(x)
print(y)
```

<details>
<summary>Řešení</summary>

```
počítám
počítám
18
```

Funkce se volá dvakrát, takže `počítám` se vypíše dvakrát. `x` je 6, `y` je 18.

Ano, vedlejší efekt má: řádek `print("počítám")`. Funkce má za úkol něco spočítat, takže by nic vypisovat neměla.

</details>

---

## Úloha 7

Které z funkcí mají vedlejší efekt? U které z nich je vedlejší efekt nežádoucí?

```python
from turtle import *

def ctverec(strana):
    for i in range(4):
        forward(strana)
        left(90)

def polovina(n):
    vysledek = n / 2
    return vysledek

def pozdrav(jmeno):
    print("Ahoj")
    print(jmeno)

def druha_mocnina(n):
    vysledek = n * n
    print(vysledek)
    return vysledek
```

<details>
<summary>Řešení</summary>

Vedlejší efekt mají `ctverec` (kreslí), `pozdrav` (vypisuje) a `druha_mocnina` (vypisuje).

- `ctverec` a `pozdrav`: vedlejší efekt je jejich úkolem, to je v pořádku.
- `druha_mocnina`: má za úkol něco spočítat, výpis je nežádoucí vedlejší efekt.
- `polovina`: žádný vedlejší efekt nemá, jen vrací hodnotu.

</details>

---

## Úloha 8

Napiš funkci `celsius_na_fahrenheit(celsius)`, která převede teplotu ze stupňů Celsia na stupně Fahrenheita a vrátí ji. Platí:

F = C · 9 / 5 + 32

Mezivýsledky ukládej do pomocných proměnných, funkce nesmí obsahovat `print`. Vyzkoušej: 0 °C je 32 °F, 100 °C je 212 °F.

<details>
<summary>Řešení</summary>

```python
def celsius_na_fahrenheit(celsius):
    nasobek = celsius * 9 / 5
    fahrenheit = nasobek + 32
    return fahrenheit

print(celsius_na_fahrenheit(0))    # 32.0
print(celsius_na_fahrenheit(100))  # 212.0
```

</details>

---

## Úloha 9

Pomocí funkce z úlohy 8 spočítej, o kolik stupňů Fahrenheita je 30 °C víc než 20 °C. Funkci neměň.

<details>
<summary>Řešení</summary>

```python
def celsius_na_fahrenheit(celsius):
    nasobek = celsius * 9 / 5
    fahrenheit = nasobek + 32
    return fahrenheit

teplejsi = celsius_na_fahrenheit(30)
chladnejsi = celsius_na_fahrenheit(20)
print(teplejsi - chladnejsi)  # 18.0
```

S návratovými hodnotami počítáme dál, proto je ukládáme do proměnných. S funkcí, která by výsledek jen vypsala, by to nešlo.

</details>
