# Procvičování – chování funkce, dokumentace a parametr (lekce 9)

Úlohy 1–5 řeš nejdřív **bez počítače**, jen v hlavě nebo na papíře. Teprve potom rozklikni řešení. Úlohy 6–8 programuj ve VS Code.

Podobné úlohy budou na začátku příští hodiny.

---

## Úloha 1

Co program vypíše?

```python
def tri_krat(n):
    vysledek = n * 3
    print(vysledek)

tri_krat(2)
x = 4
tri_krat(x)
```

<details>
<summary>Řešení</summary>

```
6
12
```

Při volání se hodnota v závorce uloží do parametru. Při prvním volání je `n = 2`. Při druhém volání je `n = 4`, protože hodnota parametru může přijít i z proměnné.

</details>

---

## Úloha 2

Želva začíná v bodě [0, 0] a míří doprava. Kde skončí a kam bude mířit? Které obecné pravidlo z hodiny funkce `krok` porušuje?

```python
from turtle import *

def krok(delka):
    forward(delka)
    left(90)

krok(50)
krok(30)
```

<details>
<summary>Řešení</summary>

Želva skončí v bodě [50, 30] a míří doleva.

Po `krok(50)` je v bodě [50, 0] a míří nahoru. Po `krok(30)` je v bodě [50, 30] a míří doleva.

Funkce porušuje pravidlo, že má vrátit želvu do původního směru. Kdo ji volá, musí sledovat, kam se želva po každém volání otočila.

</details>

---

## Úloha 3

Tahle funkce `domecek` má jinou dokumentaci než ta z hodiny. Tělo funkce nepotřebuješ, stačí dokumentace.

```python
from turtle import *

def domecek(sirka):
    """
    Nakreslí domeček se střechou.
    Začíná v levém dolním rohu, želva míří doprava.
    Skončí tam, kde začala, želva míří doprava.
    """
    ...

domecek(50)
forward(___)
domecek(100)
forward(___)
domecek(150)
```

Doplň čísla do `forward`, aby mezi domečky byla mezera 20.

<details>
<summary>Řešení</summary>

```python
domecek(50)
forward(70)
domecek(100)
forward(120)
domecek(150)
```

Želva skončí v levém dolním rohu, kde začala. Proto musí nejdřív přejet šířku domečku a pak ještě mezeru: 50 + 20 = 70, potom 100 + 20 = 120.

S funkcí z hodiny, která končí v pravém dolním rohu, by stačilo dvakrát `forward(20)`. Obojí je správně, jen musí být v dokumentaci, jak se funkce chová.

</details>

---

## Úloha 4

Co program vypíše?

```python
def vypis_dvakrat(slovo):
    print(slovo)
    print(slovo)

vypis_dvakrat("haf")
print(slovo)
```

<details>
<summary>Řešení</summary>

Nejdřív vypíše dvakrát `haf`. Pak skončí chybou:

```
NameError: name 'slovo' is not defined
```

Parametr `slovo` je lokální: existuje jen uvnitř funkce, mimo ni neexistuje.

</details>

---

## Úloha 5

Co je na funkci špatně? Najdi co nejvíc problémů.

```python
from turtle import *

def vlajka(vyska):
    """
    Nakreslí stožár s vlajkou.
    Začíná u paty stožáru, želva míří doprava.
    Skončí u paty stožáru, želva míří doprava.
    """
    color("blue")
    left(90)
    forward(vyska)
    right(90)
    forward(30)
    right(90)
    forward(20)
    right(90)
    forward(30)
    left(90)
    forward(vyska - 20)
```

<details>
<summary>Řešení</summary>

- `color("blue")`: funkce mění nastavení, které nesouvisí s jejím úkolem. Modře by se kreslilo i všechno po ní. Barvu má nastavit ten, kdo funkci volá, a to před voláním.
- Želva skončí u paty stožáru, ale míří **dolů**, ne doprava. Funkce tak nevrátí želvu do původního směru a dokumentace neříká pravdu. Na konec funkce chybí `left(90)`.

</details>

---

## Úloha 6

Napiš funkci `ctverec(strana)`, která nakreslí čtverec. Rozhodni se, kde želva skončí, a zapiš to do dokumentace. Pak nakresli tři čtverce vedle sebe o stranách 30, 60 a 90 s mezerou 10.

<details>
<summary>Řešení</summary>

```python
from turtle import *

def ctverec(strana):
    """
    Nakreslí čtverec.
    Začíná v levém dolním rohu, želva míří doprava.
    Skončí v pravém dolním rohu, želva míří doprava.
    """
    for i in range(4):
        forward(strana)
        left(90)
    forward(strana)

ctverec(30)
forward(10)
ctverec(60)
forward(10)
ctverec(90)

done()
```

Správně je i funkce, která skončí tam, kde začala (bez posledního `forward(strana)`). Mezi voláními pak musí být `forward(40)` a `forward(70)`. Hlavně musí dokumentace odpovídat tomu, co funkce dělá.

</details>

---

## Úloha 7

Napiš funkci `plot(pocet_latek)`, která nakreslí plot ze svislých latěk vysokých 50. Mezi latěmi je mezera 15. Počet latěk určuje parametr. Funkci zdokumentuj a zavolej `plot(5)`. Kde želva skončí?

<details>
<summary>Řešení</summary>

```python
from turtle import *

def plot(pocet_latek):
    """
    Nakreslí plot ze svislých latěk vysokých 50, mezi latěmi je mezera 15.
    Začíná u paty první latě, želva míří doprava.
    Skončí 15 za poslední latí, želva míří doprava.
    """
    for i in range(pocet_latek):
        left(90)
        forward(50)
        backward(50)
        right(90)
        forward(15)

plot(5)

done()
```

Pokud želva začala v bodě [0, 0], skončí v bodě [75, 0] (5 × 15) a míří doprava. Parametr je obyčejná proměnná, takže ho můžeme použít i v `range`.

</details>

---

## Úloha 8 (bonus)

Pomocí funkce `domecek` z hodiny nakresli cyklem ulici ze 4 domečků. První je široký 40 a každý další je o 20 širší. Mezi domečky je mezera 10. Šířku si spočítej do pomocné proměnné.

<details>
<summary>Řešení</summary>

```python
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

for i in range(4):
    sirka = 40 + i * 20
    domecek(sirka)
    forward(10)

done()
```

Domečky jsou široké 40, 60, 80 a 100. V každé iteraci se šířka spočítá z proměnné cyklu
