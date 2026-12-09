# Procvičování – vlastní funkce (lekce 8)

Úlohy 1–6 řeš nejdřív **bez počítače**, jen v hlavě nebo na papíře. Teprve potom rozklikni řešení. Úlohy 7–10 programuj ve VS Code.

Podobné úlohy budou na začátku příští hodiny.

---

## Úloha 1

Co program vypíše?

```python
def pozdrav():
    print("Ahoj")
    print("Jak se máš?")
print("Mám se dobře.")

pozdrav()
pozdrav()
```

<details>
<summary>Řešení</summary>

```
Mám se dobře.
Ahoj
Jak se máš?
Ahoj
Jak se máš?
```

Tělo funkce tvoří jen dva odsazené řádky. `print("Mám se dobře.")` už odsazený není, do těla nepatří, a proto se provede hned na svém místě. Definice funkci jen popíše, nic nevypíše. Tělo se provede až při volání `pozdrav()`, a to při každém volání znovu.

</details>

---

## Úloha 2

Co program vypíše?

```python
print("Začínáme")

def refren():
    print("la la la")

print("1. sloka")
refren()
print("2. sloka")
refren()
```

<details>
<summary>Řešení</summary>

```
Začínáme
1. sloka
la la la
2. sloka
la la la
```

Program se provádí shora dolů. Na řádku s `def` se funkce jen definuje, `la la la` se tam nevypíše. Vypíše se až tam, kde funkci voláme. Funkce je tu jako refrén písničky: napíšeme ho jednou a zpíváme po každé sloce.

</details>

---

## Úloha 3

Program je uložený v souboru a spouštíme ho ve VS Code. Co vypíše?

```python
def zvonek():
    print("crrr")

zvonek
zvonek()
zvonek
```

<details>
<summary>Řešení</summary>

```
crrr
```

Jen jednou. Funkci zavolají teprve závorky (operátor volání funkce). Samotné `zvonek` bez závorek funkci nezavolá, nic se nestane a Python přitom nehlásí žádnou chybu.

</details>

---

## Úloha 4

Program skončí chybou. Co stihne vypsat, na kterém řádku spadne a proč? Jak ho opravíš?

```python
print("Vstávej!")
budik()

def budik():
    print("crrr")
```

<details>
<summary>Řešení</summary>

Nejdřív vypíše `Vstávej!`. Pak spadne na řádku `budik()`:

```
NameError: name 'budik' is not defined
```

Program se provádí shora dolů. V okamžiku volání se definice funkce ještě neprovedla, Python tedy funkci `budik` ještě nezná.

Oprava: definici funkce dáme nahoru, nad volání.

```python
def budik():
    print("crrr")

print("Vstávej!")
budik()
```

</details>

---

## Úloha 5

Želva začíná v bodě [0, 0] a míří doprava. Co nakreslí, kde skončí a kam bude mířit?

```python
from turtle import *

def schod():
    left(90)
    forward(10)
    right(90)
    forward(20)

schod()
schod()
schod()

done()
```

<details>
<summary>Řešení</summary>

Nakreslí schodiště se třemi schody. Skončí v bodě [60, 30] a míří doprava.

Při každém volání se provede celé tělo funkce: 10 nahoru a 20 doprava. Další volání začíná tam, kde předchozí skončilo. Po prvním volání je želva v bodě [20, 10], po druhém v [40, 20], po třetím v [60, 30].

</details>

---

## Úloha 6

Program nakreslí řadu pouličních lamp.

```python
from turtle import *

def lampa():
    left(90)
    forward(50)
    right(90)
    circle(8)
    right(90)
    forward(50)
    left(90)

lampa()
forward(60)
lampa()
forward(60)
lampa()

done()
```

1. Kolik lamp program nakreslí?
2. Chceme, aby sloupy byly vysoké 70 místo 50. Kolik míst v programu musíš změnit?
3. Kolik míst by to bylo, kdyby program funkci nepoužíval a kód lampy byl v programu zkopírovaný pro každou lampu zvlášť?

<details>
<summary>Řešení</summary>

1. Tři lampy, funkci voláme třikrát.
2. Dvě místa: `forward(50)` nahoru a `forward(50)` zpátky dolů. Obě jsou v těle funkce, takže je měníme jen jednou a změna platí pro všechny lampy.
3. Šest míst: dvě v každé ze tří kopií. Stačí jedno přehlédnout a jedna lampa vyjde jinak.

Kdybychom výšku sloupu uložili v těle funkce do proměnné (`sloup = 50`), stačilo by změnit jedno jediné místo.

</details>

---

## Úloha 7

Program kreslí tři čtverce, kód čtverce je v něm zkopírovaný třikrát. Přepiš ho tak, aby kreslení čtverce bylo ve vlastní funkci `ctverec()`. Program musí nakreslit přesně totéž co předtím.

```python
from turtle import *

for i in range(4):
    forward(40)
    left(90)
forward(50)

for i in range(4):
    forward(40)
    left(90)
forward(50)

for i in range(4):
    forward(40)
    left(90)

done()
```

<details>
<summary>Řešení</summary>

```python
from turtle import *

def ctverec():
    for i in range(4):
        forward(40)
        left(90)

ctverec()
forward(50)
ctverec()
forward(50)
ctverec()

done()
```

V těle funkce je cyklus, to je v pořádku.

`forward(50)` patří mezi volání, ne do funkce. Kdyby byl v těle funkce, provedl by se i za posledním čtvercem a za ním by se nakreslila čára navíc. Program by pak nekreslil totéž co předtím.

</details>

---

## Úloha 8

Nakresli vánoční les ze smrků.

Napiš funkci `smrk()`:

- kmen je svislá čára dlouhá 20 nahoru,
- koruna je rovnostranný trojúhelník se stranou 40, jeho spodní strana je vodorovná a kmen se jí dotýká přesně uprostřed,
- smrk začíná u paty kmene, želva míří doprava,
- smrk končí tam, kde začal, želva míří doprava.

```text
    /\
   /  \
  /____\
    |
    |
```

Pak nakresli les z 5 smrků. Paty sousedních kmenů jsou od sebe vzdálené 50. Želva přitom kreslí po zemi čáru, ta nevadí, a to ani za posledním smrkem. Počet smrků ulož do proměnné a použij cyklus.

Tip: v rovnostranném trojúhelníku se želva na každém rohu otáčí o 120 stupňů, stejně jako na vrcholu střechy domečku.

<details>
<summary>Řešení</summary>

```python
from turtle import *

def smrk():
    left(90)
    forward(20)
    left(90)
    forward(20)
    right(120)
    forward(40)
    right(120)
    forward(40)
    right(120)
    forward(20)
    left(90)
    forward(20)
    left(90)

pocet_smrku = 5

for i in range(pocet_smrku):
    smrk()
    forward(50)

done()
```

Na vrcholu kmene se želva otočí doleva a dojde do levého rohu koruny (polovina strany, tedy 20). Obejde trojúhelník a vrátí se po spodní straně zpátky na vrchol kmene. Pak sejde po kmeni dolů a otočí se doprava.

Funkci voláme v těle cyklu: v každé iteraci se nakreslí jeden smrk a želva popojde k patě dalšího.

</details>

---

## Úloha 9

Dej každému smrku z úlohy 8 na špičku ozdobu: kolečko `circle(5)`, které sedí rovně na špičce. Změnu udělej jen v těle funkce `smrk`, zbytek programu neměň.

<details>
<summary>Řešení</summary>

```python
from turtle import *

def smrk():
    left(90)
    forward(20)
    left(90)
    forward(20)
    right(120)
    forward(40)
    # ozdoba na špičce
    right(60)
    circle(5)
    left(60)
    right(120)
    forward(40)
    right(120)
    forward(20)
    left(90)
    forward(20)
    left(90)

pocet_smrku = 5

for i in range(pocet_smrku):
    smrk()
    forward(50)

done()
```

Ozdobu jsme přidali na jedno místo a mají ji všechny smrky.

Na špičce želva míří šikmo nahoru. Kdybychom zavolali `circle(5)` rovnou, kolečko by bylo nakřivo. Proto želvu nejdřív natočíme doprava (`right(60)`), kolečko nakreslíme nad ní a pak ji vrátíme do původního směru (`left(60)`), aby korunu dokreslila jako předtím.

</details>

---

## Úloha 10 (bonus)

Nakresli ulici: domeček, smrk, domeček, smrk, domeček. Použij funkci `smrk` z úlohy 8 a tuhle funkci `domecek` z hodiny:

```python
def domecek():
    left(90)
    forward(100)
    right(30)
    forward(100)
    right(120)
    forward(100)
    right(30)
    forward(100)
    left(90)
```

Domeček začíná vlevo dole, želva míří doprava. Končí vpravo dole, želva míří doprava. Od zdi domečku k patě kmene smrku je vzdálenost 30 a od paty kmene ke zdi dalšího domečku taky 30.

<details>
<summary>Řešení</summary>

```python
from turtle import *

def domecek():
    left(90)
    forward(100)
    right(30)
    forward(100)
    right(120)
    forward(100)
    right(30)
    forward(100)
    left(90)

def smrk():
    left(90)
    forward(20)
    left(90)
    forward(20)
    right(120)
    forward(40)
    right(120)
    forward(40)
    right(120)
    forward(20)
    left(90)
    forward(20)
    left(90)

domecek()
forward(30)
smrk()
forward(30)
domecek()
forward(30)
smrk()
forward(30)
domecek()

done()
```

Domeček končí vpravo dole, takže k patě kmene stačí popojít o 30. Smrk končí tam, kde začal, tedy u paty kmene, takže k dalšímu domečku stačí zase jen 30.

Program musí obsahovat obě definice, a to nad voláními.

</details>
