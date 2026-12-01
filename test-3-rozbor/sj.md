# Rozbor testu 3 – verze A a B (skupina SJ)

Ukázky jsou vybrané z vašich řešení, upravené a bez jmen. U každé ukázky je nejdřív **zadání** (doslova z testu), pak **co řešitel chtěl udělat** a jeho kód. Zkus si sám/sama odpovědět na otázku a teprve potom rozbal rozbor.

**Červená tečka** na obrázcích značí místo, kde želva začíná.

| Verze | Úloha 1 | Úloha 2 | Bonus |
|---|---|---|---|
| A | Hradba | Mnohoúhelník | Násobky sedmi |
| B | Hřeben | Ježek | Odpočítávání |

**Co se u každé úlohy hodnotilo:** jestli tvar odpovídá zadání, jestli jsou požadované hodnoty v proměnných, jestli program funguje i po změně **jen** proměnné s počtem a jestli vypisuje, co zadání chce.

---

## 1. Odpočítávání (verze B, bonus): kolikrát se má cyklus opakovat?

> **Zadání:** Vypiš odpočítávání, každé číslo na samostatný řádek, a na posledním řádku text `Start!`. Číslo, od kterého se odpočítává, ulož do proměnné. Pro hodnotu 10 program vypíše 10, 9, …, 1 a potom `Start!`.

**Co zadání vyžaduje:** Číslo, od kterého se odpočítává, je v proměnné, takže ho jde změnit. Při `start = 5` se má vypsat 5, 4, 3, 2, 1, `Start!`. Kolikrát se cyklus opakuje, tedy **není pevné**: záleží na hodnotě `start`.

**Řešení z testu:** řešitel uložil začátek do proměnné `start` a v cyklu vypisuje `start - i`.

```python
start = 10
for i in range(10):
    print(start - i)
print("Start!")
```

Pro `start = 10` vypíše správně `10, 9, …, 1, Start!`.

**Otázka:** Co program vypíše, když první řádek změníme na `start = 5`?

<details>
<summary>Rozbor</summary>

Vypíše `5 4 3 2 1 0 -1 -2 -3 -4` a potom `Start!`.

Řešitel chtěl opakovat **tolikrát, kolik je `start`**, ale napsal `range(10)`, tedy **pevně 10krát**. Pro `start = 10` je to shodou okolností totéž, proto si chyby nevšiml. Oprava je jediné slovo:

```python
start = 10
for i in range(start):
    print(start - i)
print("Start!")
```

</details>

> **Pravidlo:** Když se má něco opakovat „tolikrát, kolik je v proměnné“, patří ta proměnná do `range`. Program pak vyzkoušej aspoň pro dvě různé hodnoty.

---

## 2. Ježek (verze B, úloha 2): o kolik se želva za jeden průchod otočí?

> **Zadání:** Nakresli ježka. Ježek je tvořen paprsky, tedy úsečkami, které všechny vycházejí z místa, kde stojí želva. Všechny paprsky jsou stejně dlouhé a sousední paprsky svírají stejný úhel, takže jsou rozložené rovnoměrně dokola. Konce paprsků nejsou ničím spojené. Kterým směrem míří první paprsek, je na tobě. Jestli budeš kreslit mořského nebo suchozemského ježka nechám na tobě. Počet paprsků a jejich délku ulož do proměnných. Program musí fungovat pro 6, 12 i 20 paprsků, když změníš jen počet paprsků. Na výstup vypiš úhel mezi sousedními paprsky ve stupních.

**Co zadání vyžaduje:** Všechny paprsky vycházejí z jednoho bodu a jsou rozložené rovnoměrně. Úhel mezi sousedními paprsky je tedy `360 / pocet`, pro 6 paprsků 60°. Program musí správně fungovat pro 6, 12 i 20.

Obě následující řešení jsou postavená stejně: želva nakreslí paprsek, vrátí se do středu a otočí se na další paprsek. Tohle je nejdůležitější ukázka.

**Řešení 2a:** řešitel jde po paprsku dopředu, otočí se čelem vzad, dojde zpátky do středu a otočí se o úhel mezi paprsky.

```python
from turtle import *

pocet = 6
delka = 100

for i in range(pocet):
    forward(delka)
    left(180)
    forward(delka)
    left(360 / pocet)

done()
```

**Řešení 2b:** řešitel chtěl, aby první paprsek mířil nahoru, proto se na začátku každého průchodu otočí doleva o 90°.

```python
from turtle import *

pocet = 6
delka = 100

for i in range(pocet):
    left(90)
    forward(delka)
    left(180)
    forward(delka)
    left(360 / pocet)

done()
```

**Otázka:** Kolik paprsků opravdu uvidíš a kam míří?

<details>
<summary>Rozbor</summary>

Sečti všechna otočení v těle cyklu. Mělo by vyjít přesně o kolik se má želva posunout k dalšímu paprsku, tedy `360 / pocet` = 60°.

| Řešení | Otočení za jeden průchod | Pro 6 paprsků |
|---|---|---|
| 2a | `left(180)` + `left(60)` = **240°** | jen **3 paprsky**, každý nakreslený dvakrát |
| 2b | `left(90)` + `left(180)` + `left(60)` = **330°** (tj. 30° doprava) | 6 paprsků natěsno ve výseči 150° |
| správně | **60°** | 6 paprsků rovnoměrně dokola |

| 2a, `pocet = 6` | 2a, `pocet = 12` | 2b, `pocet = 6` |
|:-:|:-:|:-:|
| ![](img/sj_jezek_a.png) | ![](img/sj_jezek_a_12.png) | ![](img/sj_jezek_b.png) |

**Řešení 2a krok za krokem** (`pocet = 6`; 0° = doprava, 90° = nahoru, 180° = doleva):

| Průchod | Paprsek míří | Po `left(180)` a návratu do středu želva míří | Po `left(60)` míří |
|:-:|:-:|:-:|:-:|
| 1. | **0°** | 180° | 240° |
| 2. | **240°** | 60° | 120° |
| 3. | **120°** | 300° | 0° |
| 4. | **0°** (už nakreslený) | 180° | 240° |
| 5. | **240°** (už nakreslený) | 60° | 120° |
| 6. | **120°** (už nakreslený) | 300° | 0° |

Háček je v tom, že po návratu do středu želva **nemíří tam, kam mířila před paprskem, ale opačně**. Otočení o 60° se tak přičte k opačnému směru a další paprsek je o 180° + 60° = 240° dál, ne o 60°. S `backward(delka)` by se želva vrátila bez otočení a fungovalo by to.

Pozor, řešení 2a pro 12 nebo 20 paprsků **náhodou vypadá správně**, protože paprsky z druhé strany se trefí do mezer. Kdo vyzkoušel jen 12, chybu neviděl. Proto zadání chtělo 6, 12 i 20.

V řešení 2a chybí po návratu do středu **druhé** otočení o 180°. V řešení 2b se želva na začátku otočí o 90°, ale už nikdy zpátky. Správně třeba takhle:

```python
from turtle import *

pocet = 6
delka = 100
uhel = 360 / pocet

for i in range(pocet):
    forward(delka)
    backward(delka)
    left(uhel)

print(uhel)
done()
```

![](img/sj_jezek_ok1.png)

Kdo se chce vracet otočkou, musí se otočit **znovu**. Otočení o 180° a o úhel jde spojit do jednoho příkazu:

```python
from turtle import *

pocet = 6
delka = 100
uhel = 360 / pocet

for i in range(pocet):
    forward(delka)
    left(180)
    forward(delka)
    left(180 - uhel)

print(uhel)
done()
```

</details>

> **Pravidlo:** Na konci těla cyklu musí želva stát tam, kde začíná další díl, a mířit správným směrem. Sečti všechna otočení v cyklu a ověř, že vyjde přesně tolik, kolik má.

---

## 3. Hřeben (verze B, úloha 1): kolik mezer je za posledním zubem?

> **Zadání:** Nakresli hřeben. Hřbet hřebenu je jedna vodorovná čára (ne obdélník), která začíná v místě, kde stojí želva, a vede doprava. Zuby jsou svislé čáry, které z hřbetu vybíhají nahoru, všechny jsou stejně dlouhé a mají mezi sebou stejné mezery. První zub je na levém konci hřbetu. Za posledním zubem pokračuje hřbet ještě o jednu mezeru.
>
> Náčrtek hřebenu se 4 zuby:
>
> ```
> |  |  |  |
> |  |  |  |
> +--+--+--+--
> ^ želva začíná zde
> ```
>
> Počet zubů, délku zubu a mezeru mezi zuby ulož do proměnných. Program musí nakreslit 5, 10 i 20 zubů, když změníš jen proměnnou s počtem zubů.

**Co zadání vyžaduje:** První zub stojí přímo v místě želvy, bez mezery před ním. Za posledním zubem je **právě jedna** mezera (na náčrtku `--` na konci).

**Řešení z testu:** řešitel v každém průchodu nakreslí zub (nahoru a zpátky dolů) a posune se o mezeru. Protože zadání říká „za posledním zubem pokračuje hřbet ještě o jednu mezeru“, přidal za cyklus ještě jeden `forward(mezera)`.

```python
from turtle import *

pocet = 4
delka_zubu = 60
mezera = 30

for i in range(pocet):
    left(90)
    forward(delka_zubu)
    left(180)
    forward(delka_zubu)
    left(90)
    forward(mezera)
forward(mezera)

done()
```

**Otázka:** Kolik mezer bude za posledním zubem?

<details>
<summary>Rozbor</summary>

**Dvě.** Každý průchod cyklem končí `forward(mezera)`, takže mezeru za posledním zubem už nakreslil poslední průchod. Řádek za cyklem je navíc.

![](img/sj_hreben_zle.png)

Opačná chyba se taky objevila: `forward(mezera)` **před** cyklem. Pak první zub není na levém konci hřbetu.

</details>

> **Pravidlo:** Odkrokuj si cyklus na papíře pro `pocet = 1`. Co přesně se nakreslí? Odpovídá to náčrtku?

---

## 4. Hradba (verze A, úloha 1): na pořadí otočení záleží

> **Zadání:** Nakresli hradbu se zuby. Hradba začíná v místě, kde stojí želva, a vede doprava. Skládá se z opakujícího se dílu: čára nahoru, čára doprava, čára dolů, čára doprava (mezera). Všechny čáry jsou stejně dlouhé. Jejich délka je velikost zubu. Hradba nemá spodní čáru pod zuby. Začíná prvním zubem a končí mezerou za posledním zubem.
>
> Náčrtek hradby se 3 zuby:
>
> ```
> +--+  +--+  +--+
> |  |  |  |  |  |
> +  +--+  +--+  +--
> ^ želva začíná zde
> ```
>
> Počet zubů i velikost zubu ulož do proměnných. Program musí nakreslit 3, 5 i 8 zubů, když změníš jen proměnnou s počtem zubů.

**Co zadání vyžaduje:** Jeden díl se v cyklu opakuje a má čtyři čáry v pořadí **nahoru, doprava, dolů, doprava**. Želva na začátku míří doprava.

**Řešení z testu:** řešitel v každém průchodu nakreslí čtyři stejně dlouhé čáry a mezi nimi se otáčí.

```python
from turtle import *

pocet = 3
velikost = 30

for i in range(pocet):
    forward(velikost)
    right(90)
    forward(velikost)
    right(90)
    forward(velikost)
    left(90)
    forward(velikost)
    left(90)

done()
```

**Otázka:** Co program nakreslí?

<details>
<summary>Rozbor</summary>

Otočení jsou v pořadí vpravo, vpravo, vlevo, vlevo. Želva jde doprava, dolů, doleva, dolů, takže vznikne had, který leze **dolů**, a ne hradba.

| Řešení z testu | Správně |
|:-:|:-:|
| ![](img/sj_hradba_zle.png) | ![](img/sj_hradba_ok.png) |

Správně je to nahoru, doprava, dolů, doprava:

```python
from turtle import *

pocet = 3
velikost = 30

for i in range(pocet):
    left(90)
    forward(velikost)    # nahoru
    right(90)
    forward(velikost)    # doprava (vršek zubu)
    right(90)
    forward(velikost)    # dolů
    left(90)
    forward(velikost)    # doprava (mezera)

done()
```

</details>

> **Pravidlo:** Nakresli si jeden díl na papír a ke každé čáře napiš, kam želva míří (nahoru, doprava…). Teprve potom piš `left` a `right`.

---

## 5. Mnohoúhelník (verze A, úloha 2): jedna strana = jeden `forward`

> **Zadání:** Nakresli pravidelný mnohoúhelník: všechny strany jsou stejně dlouhé a želva se v každém vrcholu otočí o stejný úhel. Mnohoúhelník začíná v místě, kde stojí želva, a první strana vede doprava. Jestli se želva ve vrcholech otáčí doleva, nebo doprava, je na tobě. Počet stran a délku strany ulož do proměnných. Program musí fungovat pro 3, 5 i 8 stran, když změníš jen počet stran. Na výstup vypiš obvod mnohoúhelníku (součet délek všech stran).

**Co zadání vyžaduje:** Želva začíná ve **vrcholu** a první strana vede **doprava**. Každá strana je dlouhá `delka`, takže obvod je `pocet * delka` a musí odpovídat tomu, co je nakreslené.

**Řešení z testu:** řešitel chce v každém průchodu nakreslit stranu a otočit se ve vrcholu. Pětiúhelník má mít strany dlouhé 100.

```python
from turtle import *

pocet = 5
delka = 100

for i in range(pocet):
    forward(delka)
    left(360 / pocet)
    forward(delka)

print(pocet * delka)
done()
```

**Otázka:** Co program nakreslí a co vypíše? Sedí vypsaný obvod s obrázkem?

<details>
<summary>Rozbor</summary>

V těle cyklu jsou **dva** `forward`. Mezi koncem jednoho průchodu a začátkem dalšího se želva neotočí, takže se dvě čáry spojí do jedné strany dlouhé **200**. Vznikne pětiúhelník se stranou 200 a želva začíná **uprostřed** spodní strany, ne ve vrcholu.

Program vypíše `500`, ale nakreslený obvod je `1000`. Obrázky níže nejsou ve stejném měřítku, rozdíl poznáš podle polohy červené tečky.

| Řešení z testu (strana 200) | Správně (strana 100) | `left` před `forward` |
|:-:|:-:|:-:|
| ![](img/sj_mnoho_zle.png) | ![](img/sj_mnoho_ok.png) | ![](img/sj_mnoho_otoceni.png) |

```python
from turtle import *

pocet = 5
delka = 100

for i in range(pocet):
    forward(delka)
    left(360 / pocet)

print(pocet * delka)
done()
```

Třetí obrázek ukazuje jinou drobnost, která se taky objevila: když je `left` v cyklu **před** `forward`, první strana nevede doprava, ale šikmo nahoru.

</details>

> **Pravidlo:** Vypsaný výsledek musí odpovídat tomu, co želva opravdu nakreslila.

---

## 6. Výpis a `done()` (mnohoúhelník i ježek)

Mnohoúhelník měl vypsat obvod, ježek úhel mezi paprsky. Několik řešení mělo výpis takhle:

```python
done()
print(pocet * delka)
```

**Otázka:** Kdy se obvod vypíše?

<details>
<summary>Rozbor</summary>

`done()` čeká, dokud nezavřeš okno se želvou. Obvod se tedy vypíše až **po zavření okna**. Patří to obráceně: nejdřív `print`, na úplný konec `done()`.

Když je v jednom souboru víc úloh a každá končí `done()`, po zavření prvního okna program spadne na chybu `turtle.Terminator` a další úlohy se vůbec nespustí. **Každá úloha patří do vlastního souboru.**

</details>

> **Pravidlo:** `print` dej před `done()`. `done()` patří jen jednou, na konec souboru.

---

## 7. Tři chyby, které program shodí

Všechny tři jsou z ježka (verze B, úloha 2). Co se stane?

**a)** Řešitel chtěl nastavit rychlost želvy:

```python
import turtle

speed(3)
```

**b)** Řešitel chtěl 20 paprsků. Úhel spočítal jako `360 / 20` a stejnou proměnnou použil i jako počet opakování:

```python
from turtle import *

uhel = 360 / 20
for i in range(uhel):
    forward(100)
    backward(100)
    left(uhel)

done()
```

**c)** Řešitel chtěl nastavit nejvyšší rychlost:

```python
from turtle import *

speed = 0
speed(0)
```

<details>
<summary>Rozbor</summary>

**a)** `NameError: name 'speed' is not defined`. Po `import turtle` je potřeba psát `turtle.speed(3)`. My používáme `from turtle import *`, pak stačí `speed(3)`.

**b)** `TypeError: 'float' object cannot be interpreted as an integer`. Dělení `/` dává vždy desetinné číslo (`18.0`) a `range` potřebuje celé číslo. I kdyby to nespadlo, cyklus by proběhl 18krát, ne 20krát: **úhel a počet jsou dvě různé věci** a patří do dvou proměnných:

```python
pocet = 20
uhel = 360 / pocet
for i in range(pocet):
    ...
```

**c)** `TypeError: 'int' object is not callable`. `speed = 0` nenastaví rychlost, ale **přepíše** funkci `speed` číslem 0. Funkce se volá se závorkami: `speed(0)`.

</details>

---

## 8. Násobky sedmi (verze A, bonus): o jedna vedle

> **Zadání:** Vypiš násobky čísla 7 (7, 14, 21, …), každý na samostatný řádek. Kolik násobků se má vypsat, ulož do proměnné. Pro hodnotu 10 program vypíše násobky od 7 do 70.

**Co zadání vyžaduje:** Pro `pocet = 10` se vypíše 10 řádků: `7`, `14`, …, `70`. Na každém řádku je jen jedno číslo.

**Řešení z testu:** řešitel ví, že `i` začíná nulou, proto pořadí vypisuje jako `i + 1`, a násobek počítá jako `7 * i`.

```python
pocet = 10
for i in range(pocet):
    print(i + 1, 7 * i)
```

**Otázka:** Co vypíše?

<details>
<summary>Rozbor</summary>

Vypíše `1 0`, `2 7`, … `10 63`. U pořadového čísla řešitel na `+ 1` myslel, u násobku ne, takže násobek je o jeden pozadu (od 0 do 63 místo od 7 do 70). Navíc vypisuje pořadové číslo, které zadání nechtělo.

Dvě správná řešení:

```python
pocet = 10
for i in range(pocet):
    print(7 * (i + 1))
```

```python
pocet = 10
nasobek = 0
for i in range(pocet):
    nasobek = nasobek + 7
    print(nasobek)
```

</details>

---

## 9. Názvy proměnných

| Nesrozumitelné | Srozumitelné |
|---|---|
| `kocka = 30`, `pes = 90` | `velikost_zubu = 30`, `uhel = 90` |
| `x = 4`, později `x = 50`, pak `x = 8` | `pocet_zubu = 4`, `pocet_paprsku = 50`, `start = 8` |
| `delka = 20` (a je to mezera) | `mezera = 20` |

Program funguje i s nesrozumitelnými názvy, ale nikdo (ani ty za týden) nepozná, co která proměnná znamená. Jedna proměnná má mít jeden význam. Zadání většinou název napoví: „počet zubů“ je `pocet_zubu`, „velikost zubu“ je `velikost_zubu`.

---

## Kontrolní seznam před odevzdáním

- [ ] Počet i délky jsou v proměnných a v `range` je proměnná, ne číslo.
- [ ] Program jsem vyzkoušel/a pro všechny hodnoty ze zadání (třeba 6, 12 i 20).
- [ ] Želva začíná tam, kde chce zadání, a první čára vede správným směrem. Výsledek odpovídá náčrtku.
- [ ] Vypisuju to, co chce zadání, a `print` je před `done()`.
- [ ] Každá úloha je ve vlastním souboru s příponou `.py` a jde spustit bez chyby.
