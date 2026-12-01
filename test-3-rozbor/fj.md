# Rozbor testu 3 – verze C a D (skupina FJ)

Ukázky jsou vybrané z vašich řešení, upravené a bez jmen. U každé ukázky je nejdřív **zadání** (doslova z testu), pak **co řešitel chtěl udělat** a jeho kód. Zkus si sám/sama odpovědět na otázku a teprve potom rozbal rozbor.

**Červená tečka** na obrázcích značí místo, kde želva začíná.

| Verze | Úloha 1 | Úloha 2 | Bonus |
|---|---|---|---|
| C | Řada čtverců | Cibule | Dvojnásobky |
| D | Had | Korále | Druhé mocniny |

**Co se u každé úlohy hodnotilo:** jestli tvar odpovídá zadání, jestli jsou požadované hodnoty v proměnných, jestli program funguje i po změně **jen** proměnné s počtem a jestli vypisuje, co zadání chce.

---

## Zadání cibule (verze C, úloha 2), platí pro ukázky 1–3

> **Zadání:** Nakresli cibuli z kružnic. Kružnice kresli příkazem `circle`. Každá kružnice začíná v místě, kde želva stojí na začátku programu, a želva přitom míří doprava. Všechny kružnice se tak dotýkají v jednom bodě dole a každá větší obepíná všechny menší. První kružnice má poloměr 20 a každá další má poloměr o 10 větší.
>
> Počet kružnic, počáteční poloměr i přírůstek ulož do proměnných. Program musí fungovat pro 4, 8 i 12 kružnic, když změníš jen počet kružnic. Na konci vypiš na výstup poloměr, který by měla další kružnice.

**Co zadání vyžaduje:**
- Pro 4 kružnice mají poloměry 20, 30, 40, 50. Na výstup patří `60`, tedy poloměr, který by měla pátá kružnice.
- Kolik kružnic se nakreslí, **není pevné**: změnou proměnné `pocet` na 8 se nakreslí 8 kružnic (20 až 90) a vypíše se `100`.
- Jedna kružnice = jeden průchod cyklem. Po nakreslení se poloměr zvětší o přírůstek.

---

## 1. Cibule: co je v proměnné po skončení cyklu?

**Řešení z testu:** řešitel v každém průchodu nakreslí kružnici a zvětší poloměr o přírůstek. Na konci chce vypsat poloměr další kružnice, a protože „další“ znamená „o přírůstek větší“, přičte přírůstek.

```python
from turtle import *

pocet = 4
polomer = 20
prirustek = 10

for i in range(pocet):
    circle(polomer)
    polomer = polomer + prirustek

print(polomer + prirustek)
done()
```

**Otázka:** Kružnice se nakreslí správně. Co program vypíše?

<details>
<summary>Rozbor</summary>

Vypíše `70`, správně je `60`. Projdi si cyklus v tabulce:

| Průchod | Nakreslí `circle(polomer)` | `polomer` po přičtení |
|:-:|:-:|:-:|
| 1. | 20 | 30 |
| 2. | 30 | 40 |
| 3. | 40 | 50 |
| 4. | 50 | **60** |

Cyklus už přírůstek přičetl i po poslední kružnici. Po skončení cyklu je tedy v proměnné `polomer` přesně poloměr další kružnice. Stačí `print(polomer)`, řešitel přičetl přírůstek podruhé.

Jiné správné řešení, kde se `polomer` nemění a poloměr se počítá z `i`:

```python
from turtle import *

pocet = 4
polomer = 20
prirustek = 10

for i in range(pocet):
    circle(polomer + i * prirustek)

print(polomer + pocet * prirustek)
done()
```

</details>

> **Pravidlo:** Když si nejsi jistý/á, co je v proměnné, nakresli si tabulku průchodů cyklem.

---

## 2. Cibule: měníš správnou proměnnou?

**Řešení z testu:** řešitel v každém průchodu nakreslí kružnici a vedle ní kružnici o přírůstek větší. Pak chce, aby další kružnice byla ještě větší, a proto zvětší přírůstek.

```python
from turtle import *

pocet = 4
polomer = 20
prirustek = 10

for i in range(pocet):
    circle(polomer)
    circle(polomer + prirustek)
    prirustek = polomer + prirustek

done()
```

**Otázka:** Jaké poloměry budou mít nakreslené kružnice?

<details>
<summary>Rozbor</summary>

| Průchod | Nakreslí kružnice | `prirustek` po změně |
|:-:|:-:|:-:|
| 1. | 20 a 30 | 30 |
| 2. | 20 a 50 | 50 |
| 3. | 20 a 70 | 70 |
| 4. | 20 a 90 | 90 |

Mění se **přírůstek**, ne poloměr. Kružnice 20 se kreslí čtyřikrát přes sebe, ostatní poloměry rostou po 20, ne po 10. Místo 4 kružnic se nakreslí 8 (z toho 5 různých). Poloměr další kružnice se nevypisuje.

| Řešení z testu | Správně |
|:-:|:-:|
| ![](img/fj_cibule_promenna.png) | ![](img/fj_cibule_ok2.png) |

</details>

> **Pravidlo:** Jeden průchod cyklem = jedna kružnice. Přírůstek je pořád stejný (10), mění se poloměr.

---

## 3. Cibule: tělo cyklu je jeden krok, ne celý obrázek

**Řešení z testu:** řešitel ví, že kružnice jsou 20, 30, 40 a 50, a napsal je do cyklu všechny. Cyklus opakuje 12krát, protože zadání zmiňuje 12 kružnic.

```python
from turtle import *

r = 20
for i in range(12):
    circle(r)
    circle(r + 10)
    circle(r + 20)
    circle(r + 30)

done()
```

**Otázka:** Kolik různých kružnic se nakreslí? Co se stane, když chceš 8 kružnic?

<details>
<summary>Rozbor</summary>

Obrázek **vypadá správně**: 4 kružnice 20, 30, 40, 50.

![](img/fj_cibule_cela.png)

Cyklus ale celé čtyři kružnice jen dvanáctkrát nakreslí přes sebe. Různé kružnice jsou pořád jen 4. Pro 8 nebo 12 kružnic nejde program upravit změnou jedné proměnné, musel by se přepsat. Počet kružnic, poloměr ani přírůstek nejsou v proměnných a poloměr další kružnice se nevypisuje.

Do těla cyklu patří **jeden krok, který se opakuje** (jedna kružnice), ne celý obrázek. `range` pak říká, kolikrát se ten krok zopakuje. Správné řešení je v ukázce 1.

</details>

---

## Zadání řady čtverců (verze C, úloha 1), platí pro ukázky 4 a 5

> **Zadání:** Nakresli vodorovnou řadu stejně velkých čtverců. Levý dolní roh prvního čtverce je v místě, kde stojí želva, a řada pokračuje doprava. Čtverce stojí těsně vedle sebe: sousední čtverce mají jednu svislou stranu společnou a všechny stojí na stejné vodorovné čáře.
>
> Náčrtek řady 3 čtverců:
>
> ```
> +--+--+--+
> |  |  |  |
> +--+--+--+
> ^ želva začíná zde
> ```
>
> Počet čtverců i jejich velikost ulož do proměnných. Program musí nakreslit 3, 5 i 8 čtverců, když změníš jen proměnnou s počtem čtverců.

**Co zadání vyžaduje:** Želva stojí v **levém dolním** rohu prvního čtverce, čtverce jsou tedy **nad** vodorovnou čarou a řada jde doprava. Počet čtverců jde měnit jednou proměnnou.

---

## 4. Řada čtverců: čtverec nad, nebo pod čarou?

**Řešení z testu:** řešitel nakreslí čtverec tak, že čtyřikrát udělá stranu a otočí se o 90°. Otáčí se doprava.

```python
for j in range(4):
    forward(strana)
    right(90)
```

**Otázka:** V kterém rohu čtverce bude želva? Co by se změnilo s `left(90)`?

<details>
<summary>Rozbor</summary>

| `right(90)`: čtverec **pod** čarou | `left(90)`: čtverec **nad** čarou |
|:-:|:-:|
| ![](img/fj_ctverec_pod.png) | ![](img/fj_ctverec_nad.png) |

S `right` se čtverec nakreslí pod čáru a želva je v jeho **levém horním** rohu. Zadání chtělo levý dolní roh, takže správně je `left(90)`.

</details>

> **Pravidlo:** Podívej se na náčrtek, kde má želva stát, a podle toho zvol `left`, nebo `right`.

---

## 5. Řada čtverců s vlastní funkcí: definice, volání a parametr

**Řešení z testu:** řešitel chtěl čtverec nakreslit vlastní funkcí (téma lekce 8). Napsal funkci s dokumentačním řetězcem a v cyklu ji volá pro každý čtverec.

```python
from turtle import *

strana = 60

def ctverec():
    """Nakreslí čtverec."""

for i in range(5):
    ctverec(8)

done()
```

**Otázka:** Co se stane po spuštění?

<details>
<summary>Rozbor</summary>

Program spadne: `TypeError: ctverec() takes 0 positional arguments but 1 was given`.

Jsou tam dvě chyby:

1. **Funkce nic nedělá.** Má jen dokumentační řetězec (to je dobře), ale chybí v ní příkazy, které čtverec nakreslí.
2. **Volání nesedí s definicí.** `ctverec(8)` předává jeden argument, ale `def ctverec():` žádný parametr nemá.

Navíc je počet čtverců napsaný natvrdo (`range(5)`) místo v proměnné.

Správně, s parametrem `strana`:

```python
from turtle import *

pocet = 5
strana = 60

def ctverec(strana):
    """Nakreslí čtverec nad čarou. Skončí tam, kde začal, a míří stejně."""
    for j in range(4):
        forward(strana)
        left(90)

for i in range(pocet):
    ctverec(strana)
    forward(strana)

done()
```

![](img/fj_funkce_ok.png)

Dokumentační řetězec říká, kde funkce skončí. Díky tomu je jasné, že po ní stačí `forward(strana)` a želva stojí na začátku dalšího čtverce.

</details>

> **Pravidlo:** Funkce dělá jen to, co je v jejím těle. Kolik parametrů má `def`, tolik argumentů předáš při volání.

---

## Zadání korálů (verze D, úloha 2), platí pro ukázky 6 a 7

> **Zadání:** Nakresli šňůru korálů. Šňůra je vodorovná čára, která začíná v místě, kde stojí želva, a vede doprava. Korále jsou stejně velké kružnice nakreslené příkazem `circle`. Každý korál stojí na šňůře: šňůry se dotýká ve svém nejnižším bodě a je celý nad ní. Sousední korále se navzájem dotýkají. První korál stojí na levém konci šňůry. Za posledním korálem pokračuje šňůra ještě o jeden průměr korálu.
>
> Počet korálů a poloměr ulož do proměnných. Program musí fungovat pro 3, 6 i 8 korálů, když změníš jen počet korálů. Na výstup vypiš délku šňůry, kterou želva nakreslila.

**Co zadání vyžaduje:**
- Šňůra začíná u želvy a první korál stojí na jejím **levém konci**, bez mezery před ním.
- Sousední korále se dotýkají, takže jsou od sebe vzdálené o průměr (`2 * polomer`).
- Za posledním korálem pokračuje šňůra **o jeden** průměr.
- Vypsaná délka se spočítá z proměnných a sedí s tím, co želva nakreslila.

---

## 6. Korále: kde začíná a kde končí šňůra

**Řešení z testu:** řešitel nejdřív nakreslí kus šňůry, pak v cyklu střídá korál a posun o průměr. Protože zadání říká „za posledním korálem pokračuje šňůra ještě o jeden průměr“, přidal za cyklus ještě jeden posun.

```python
from turtle import *

pocet = 3
polomer = 20

forward(2 * polomer)
for i in range(pocet):
    circle(polomer)
    forward(2 * polomer)
forward(2 * polomer)

done()
```

**Otázka:** Stojí první korál na levém konci šňůry? Kolik šňůry je za posledním korálem?

<details>
<summary>Rozbor</summary>

Korále se dotýkají a stojí na šňůře, ale:

- `forward` **před** cyklem odsune první korál od levého konce šňůry,
- za posledním korálem je šňůra **o průměr delší**: jeden posun udělal už poslední průchod cyklem, ten za cyklem je navíc,
- délka šňůry se nevypisuje.

Uznávala se dvě čtení zadání. Obě musí vypsat délku, která odpovídá obrázku:

| Řešení z testu | Správně A | Správně B |
|:-:|:-:|:-:|
| ![](img/fj_korale_zle.png) | ![](img/fj_korale_A.png) | ![](img/fj_korale_B.png) |

**A:** první korál se dotýká šňůry přesně v místě, kde stojí želva. Vypíše `120`.

```python
from turtle import *

pocet = 3
polomer = 20

for i in range(pocet):
    circle(polomer)
    forward(2 * polomer)

print(2 * polomer * pocet)
done()
```

**B:** korál je celý nad šňůrou a začíná na jejím levém konci. Vypíše `160`.

```python
from turtle import *

pocet = 3
polomer = 20

for i in range(pocet):
    forward(polomer)
    circle(polomer)
    forward(polomer)
forward(2 * polomer)

print(2 * polomer * pocet + 2 * polomer)
done()
```

</details>

> **Pravidlo:** Odkrokuj si cyklus pro jeden korál. Délku spočítej z proměnných (ne natvrdo) a zkontroluj, že sedí s tím, co želva nakreslila. Pak změň `pocet` a zkontroluj znovu.

---

## 7. Korále: proměnná cyklu po skončení cyklu

**Řešení z testu:** řešitel kreslí korál vlastní funkcí (správně a hezky). Délku šňůry počítá tak, že vezme poslední hodnotu `i` z cyklu.

```python
from turtle import *

pocet = 6
polomer = 10

def koral():
    """Nakreslí korál a posune se na místo dalšího korálu."""
    circle(polomer)
    forward(2 * polomer)

for i in range(pocet):
    koral()

print(2 * polomer * (i + 1))
done()
```

**Otázka:** Program funguje a vypíše `120`. Je na něm přesto něco špatně?

<details>
<summary>Rozbor</summary>

Funguje to, protože po cyklu zůstane v `i` poslední hodnota `pocet - 1`, takže `i + 1` je rovno `pocet`. Je to ale **křehké a špatně čitelné**. Při `pocet = 0` cyklus neproběhne ani jednou, `i` vůbec nevznikne a program spadne na `NameError: name 'i' is not defined`.

Počet korálů už v programu je, v proměnné `pocet`:

```python
print(2 * polomer * pocet)
```

Proměnnou cyklu používej jen **uvnitř** cyklu.

</details>

---

## 8. Druhé mocniny (verze D, bonus): formát výstupu a proměnná cyklu

> **Zadání:** Vypiš čísla od 1, každé na samostatný řádek, a na stejném řádku za ním jeho druhou mocninu oddělenou mezerou. Do kolika se má počítat, ulož do proměnné. Pro hodnotu 10 je první řádek `1 1` a poslední `10 100`.

**Co zadání vyžaduje:** Na řádku jsou jen dvě čísla oddělená mezerou, například `3 9`. Do kolika se počítá, je v proměnné.

**Řešení z testu:** řešitel ví, že `i` začíná nulou, proto si ho na začátku těla cyklu zvětší o 1. Výsledek chtěl vypsat hezky větou.

```python
pocet = 10
for i in range(pocet):
    i = i + 1
    print("mocnina z", i, "se rovná", i * i)
```

**Otázka:** Co vypíše? Odpovídá to zadání?

<details>
<summary>Rozbor</summary>

Vypíše `mocnina z 1 se rovná 1` … `mocnina z 10 se rovná 100`. Čísla jsou správně, ale **formát** ne. Zadání chtělo přesně `1 1` … `10 100`. Výstup programu často čte jiný program, proto je potřeba dodržet formát přesně.

`i = i + 1` přepisuje proměnnou cyklu. Python to dovolí (v dalším průchodu `i` stejně dostane další hodnotu z `range`), ale je to matoucí. Lepší je nová proměnná:

```python
pocet = 10
for i in range(pocet):
    cislo = i + 1
    print(cislo, cislo * cislo)
```

`(i + 1) ** 2` je taky správně. `from math import *`, které se v několika řešeních objevilo, tu není potřeba, nic z modulu `math` se nepoužívá.

</details>

---

## 9. Dvojnásobky (verze C, bonus): `done()` patří jen k želvě

> **Zadání:** Vypiš čísla od 1, každé na samostatný řádek, a na stejném řádku za ním jeho dvojnásobek oddělený mezerou. Do kolika se má počítat, ulož do proměnné. Pro hodnotu 10 je první řádek `1 2` a poslední `10 20`.

**Řešení z testu:** výpis je správně. Řešitel byl zvyklý z úloh se želvou psát na konec `done()`, tak ho napsal i sem.

```python
do_kolika = 10
for i in range(do_kolika):
    print(i + 1, 2 * (i + 1))
done()
```

**Otázka:** Co se stane po vypsání čísel?

<details>
<summary>Rozbor</summary>

Vypíše správně `1 2` … `10 20`, ale pak spadne: `NameError: name 'done' is not defined`. `done()` patří k želvě (čeká, než zavřeš okno). Program bez želvy ho nepotřebuje a bez `from turtle import *` ho ani nezná.

U programů se želvou dej `print` **před** `done()`. Jinak se výsledek vypíše až po zavření okna.

</details>

---

## 10. Nedokončený řádek shodí celý program

Tohle je nedokončený pokus o bonus Druhé mocniny (ukázka 8). Řešitel nestihl program dopsat.

```python
pocet = 10
print("Druhé mocniny:")
cislo = k
for i in range(pocet)
```

**Otázka:** Co program vypíše? Vypíše aspoň `Druhé mocniny:`?

<details>
<summary>Rozbor</summary>

**Nevypíše nic**, ani první řádek. Python nejdřív zkontroluje, jestli je celý soubor správně napsaný. U `for` chybí dvojtečka, takže skončí na `SyntaxError: expected ':'` a nespustí ani jeden řádek. Kdyby byl ve stejném souboru i hotový had, nespustil by se ani on.

Když nestihneš úlohu dopsat, **nedokončené řádky zakomentuj** (`#` na začátek). Zbytek programu pak běží a dostaneš body za to, co funguje.

</details>

---

## 11. Had (verze D, úloha 1): pro inspiraci

> **Zadání:** Nakresli hada, který se klikatí nahoru. Had začíná v místě, kde stojí želva, a skládá se ze smyček. Jedna smyčka je: dlouhá čára doprava, krátká čára nahoru, dlouhá čára doleva, krátká čára nahoru. Další smyčka navazuje přesně tam, kde předchozí skončila. Všechny dlouhé čáry jsou stejně dlouhé, všechny krátké čáry taky. Jestli had končí poslední krátkou čarou nahoru, nebo dlouhou čarou doleva, je na tobě.
>
> Náčrtek hada se 2 smyčkami:
>
> ```
> +
> |
> +----------+
>            |
> +----------+
> |
> +----------+
>            |
> +----------+
> ^ želva začíná zde
> ```
>
> Počet smyček, délku dlouhé čáry a délku krátké čáry ulož do proměnných. Program musí nakreslit 2, 4 i 6 smyček, když změníš jen proměnnou s počtem smyček.

Hada měli všichni, kdo psali verzi D, správně. Takhle vypadá řešení, kde je jedna smyčka vlastní funkce (téma lekce 8):

```python
from turtle import *

pocet = 3
dlouha = 100
kratka = 30

def smycka():
    """Nakreslí jednu smyčku hada. Skončí nad začátkem a míří doprava."""
    forward(dlouha)
    left(90)
    forward(kratka)
    left(90)
    forward(dlouha)
    right(90)
    forward(kratka)
    right(90)

for i in range(pocet):
    smycka()

done()
```

![](img/fj_had_funkce.png)

Dokumentační řetězec říká, kde funkce skončí a kam želva míří. Proto je jasné, že další smyčka může začít hned.

---

## Kontrolní seznam před odevzdáním

- [ ] Počet i délky jsou v proměnných a v `range` je proměnná, ne číslo.
- [ ] Program jsem vyzkoušel/a pro všechny hodnoty ze zadání (třeba 4, 8 i 12).
- [ ] Želva začíná tam, kde chce zadání (který roh, který konec čáry). Výsledek odpovídá náčrtku.
- [ ] Vypisuju přesně to, co chce zadání, ve stejném formátu, a `print` je před `done()`.
- [ ] Soubor má příponu `.py` a jde spustit bez chyby. Co nestihnu, zakomentuju.
