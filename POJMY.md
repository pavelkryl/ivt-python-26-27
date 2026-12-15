# Slovníček pojmů – Úvod do programování

Pojmy z lekcí 1–11. Slovníček se bude průběžně doplňovat.

---

## Program a jeho spuštění

**Program**
Posloupnost příkazů, které počítač provede. Píšeme ho jako text do souboru (u nás s příponou `.py`).

**Python**
Programovací jazyk, ve kterém píšeme naše programy. Má přesná pravidla zápisu, kterým počítač rozumí.

**VS Code**
Editor, ve kterém programy píšeme a spouštíme. Program sám neprovádí: předá ho interpretu `python3`.

**Příkaz**
Jeden pokyn pro počítač, obvykle na jednom řádku.
Příklad: `print("Ahoj")`

**Lineární provádění (řádek po řádku)**
Program se provádí příkaz po příkazu, shora dolů. Pořadí řádků proto mění výsledek.

```python
print("první")
print("druhý")
```
Vypíše nejdřív `první`, potom `druhý`.

**Výpis programu**
To, co program vypíše. Ve VS Code ho najdeš v okně terminálu ve spodní části obrazovky.
Pozor, neplést s výstupem funkce: ten je návratová hodnota (viz sekce Funkce). Vypisování je vedlejší efekt.

**print**
Funkce, která vypíše hodnotu do terminálu. Umí vypsat text i číslo. Vypsání je vedlejší efekt funkce `print`, žádnou hodnotu nevrací.

```python
print("Ahoj")
print(42)
```

---

## Hodnoty a operace

**Literál**
Hodnota zapsaná přímo v kódu.

**Textový literál**
Text v uvozovkách, například `"Ahoj"` nebo `"42"`. Python s ním zachází jako s textem, i když obsahuje číslice.

**Číselný literál**
Číslo zapsané bez uvozovek, například `42` nebo `3.14`. Python s ním umí počítat.

Rozdíl mezi nimi:

```python
print(2 + 3)      # vypíše 5
print("2" + "3")  # vypíše 23 (texty se spojí)
```

**Aritmetické operátory**
`+` sčítání, `-` odčítání, `*` násobení, `/` dělení.
Pozor: `/` dává vždy desetinné číslo, například `6 / 2` je `3.0`.

---

## Syntaxe a sémantika

**Syntaxe**
Pravidla, jak se kód správně zapisuje (závorky, uvozovky, pořadí znaků). Když zápis pravidla porušuje, Python program vůbec nespustí.

**Sémantika**
Co zapsaný kód znamená, tedy co se stane, když ho počítač provede.

**Různý zápis, stejná sémantika**
Dva zápisy mohou vypadat jinak a znamenat totéž:

```python
print(5)
print(2 + 3)
```
Oba řádky vypíšou `5`.

---

## Proměnné

**Proměnná**
Pojmenované místo, kam si program uloží hodnotu, aby ji mohl použít později.

```python
strana = 100
print(strana)
```

**Název proměnné**
Pravidla:
- může obsahovat písmena, číslice a podtržítko `_`,
- nesmí začínat číslicí,
- nesmí obsahovat mezeru ani pomlčku,
- nesmí to být vyhrazené slovo Pythonu (například `for`, `if`),
- záleží na velikosti písmen: `delka` a `Delka` jsou dvě různé proměnné.
- měl by být psaný `snake_case` konvencí
- měl by být psaný malými písmeny
- měli bychom vynechat diakritiku
- měl by vystihovat význam proměnné, nebojte se delších názvů

Platné: `delka`, `delka_schodu`, `x2`
Neplatné: `2x`, `delka schodu`, `delka-schodu`

**x = x + 1**
Nejde o rovnici: `=` tu znamená „ulož“. Provádí se ve dvou krocích:
1. nejdřív se spočítá pravá strana (vezme se současná hodnota `x` a přičte se 1),
2. pak se štítek `x` přelepí na výsledek.

```python
x = 5
x = x + 1
print(x)  # vypíše 6
```

Pozor, nefunguje to jako vzorec v Excelu: do proměnné se uloží hodnota, ne postup výpočtu.

```python
cena = 100
pocet = 3
celkem = cena * pocet
pocet = 5
print(celkem)  # vypíše 300, ne 500
```

**Proč proměnné u schodů**
Když je délka schodu v proměnné, změníš ji na jednom místě a změní se všechny schody. Bez proměnné bys musel/a přepsat každé číslo zvlášť.

---

## Želva

**Želva (turtle)**
Knihovna Pythonu pro kreslení. Želva se pohybuje po obrazovce podle příkazů a za sebou kreslí čáru.

```python
from turtle import *

forward(100)  # dopředu o 100
backward(30)  # couvnout o 30, směr se nezmění
left(90)      # otočit vlevo o 90 stupňů
right(90)     # otočit vpravo o 90 stupňů

done()
```

**circle**
`circle(50)` nakreslí kružnici s poloměrem 50. Želva jde proti směru hodinových ručiček, střed kružnice má po levé ruce. Skončí tam, kde začala, a míří stejným směrem.

`circle(50, 90)` nakreslí jen kus kružnice: druhý parametr je **výseč**, tedy kolik stupňů z celé kružnice se nakreslí.

**speed**
`speed(0)` na začátku programu: želva kreslí nejrychleji, jak umí.

**done()**
Patří na konec programu se želvou spouštěného ze souboru. Bez něj se okno s kresbou po doběhnutí programu hned zavře.

---

## Interpret

**Interpret (python3)**
Program, který čte kód v Pythonu a provádí ho. Používá se ve dvou režimech:

**Interaktivní režim**
Spustíš `python3` v terminálu bez souboru. Píšeš příkazy po jednom a každý se hned provede. Hodí se na zkoušení a jako kalkulačka.

**Neinteraktivní spuštění**
Interpret provede celý program ze souboru, například když program spustíš ve VS Code.

**Prompt `>>>`**
Výzva interaktivního interpretu: čeká na další příkaz.

**Prompt `...`**
Interpret čeká na pokračování příkazu, protože ho považuje za nedokončený (třeba chybí zavírací závorka). Doplň, co chybí, nebo odešli prázdný řádek.
Objeví se také po řádku s `for` a dvojtečkou: interpret čeká na tělo cyklu. Prázdný řádek (Enter) tělo ukončí a cyklus se provede.

**Ukončení interpretu**
`Ctrl-D`, nebo příkaz `exit()`.

**Interpret jako kalkulačka**
V interaktivním režimu napíšeš výpočet a interpret hned ukáže výsledek, `print` není potřeba.

---

## Cyklus

**Cyklus (loop)**
Opakuje skupinu příkazů vícekrát, takže je nemusíme kopírovat. Místo 48 řádků pro 12 schodů napíšeme 5.

```python
from turtle import *

for i in range(12):
    forward(20)
    left(90)
    forward(20)
    right(90)

done()
```

**Cyklus for a range**
`for i in range(12):` znamená „proveď tělo cyklu 12x“. Na konci řádku je vždy dvojtečka.

**Tělo cyklu (loop body)**
Odsazené řádky pod `for`. Opakují se. Tělo končí prvním řádkem, který už odsazený není.

```python
for i in range(3):
    print("Ahoj")
print("Konec")
```
Vypíše 3x `Ahoj` a pak jednou `Konec`, protože `print("Konec")` není odsazený, a tedy není v těle cyklu.

**Odsazení (indentation)**
Mezery na začátku řádku. V Pythonu je součástí syntaxe, ne ozdobou: určuje, co patří do těla cyklu. Ve VS Code odsazujeme klávesou Tab, editor vloží 4 mezery.
Chybějící odsazení skončí chybou `IndentationError`.

**Iterace**
Jedno provedení těla cyklu. Druhá iterace je druhé opakování.

**Proměnná cyklu (`i`)**
V každé iteraci má jinou hodnotu. `range(3)` jí postupně dá hodnoty 0, 1, 2: začíná nulou a končí **před** trojkou. Ve druhé iteraci má tedy `i` hodnotu 1.

```python
for i in range(3):
    print(i)
```
Vypíše `0`, `1`, `2`.

Cyklus si můžeme představit jako opakované přiřazení a tělo:

```python
i = 0
print(i)
i = 1
print(i)
i = 2
print(i)
```

Proměnnou cyklu můžeme použít v těle, například aby každá čára byla delší než předchozí:

```python
for i in range(40):
    forward(5 * i)
    left(90)
```

**Vlastní proměnná, která se v cyklu mění**
Stejnou spirálu nakreslíme i bez `i`, pomocí `x = x + 1` v těle cyklu:

```python
delka = 5
for i in range(40):
    forward(delka)
    left(90)
    delka = delka + 5
```
V první iteraci se spočítá `5 + 5`, tedy 10, a štítek `delka` se přelepí na 10. Ve druhé `10 + 5`, tedy 15, a tak dál.

---

## Moduly a import

**Modul (knihovna)**
Soubor s hotovými funkcemi, které nejsou přímo součástí Pythonu. Modulu se často říká také knihovna. Například `forward` a `left` jsou v modulu `turtle`. Naopak `print` je součástí Pythonu a nic importovat nemusíme.

**Import**
Než funkce z modulu použijeme, musíme modul naimportovat. Jsou dva způsoby.

S předponou: funkce voláme s názvem modulu a tečkou.

```python
import turtle

turtle.forward(100)
turtle.left(90)
```

S hvězdičkou: všechny funkce z modulu jsou k dispozici rovnou, bez předpony.

```python
from turtle import *

forward(100)
left(90)
```

**math**
Modul s matematickými funkcemi. Importujeme ho s předponou.

```python
import math

odmocnina = math.sqrt(16)
print(odmocnina)  # vypíše 4.0
```

`math.sqrt(x)` vrátí odmocninu z `x`.

**scipy**
Modul s vědeckými výpočty a fyzikálními konstantami. Na rozdíl od `math` není součástí základního Pythonu, v učebně je ale nainstalovaný. Rychlost světla (v m/s) z něj naimportujeme takhle:

```python
from scipy.constants import speed_of_light

print(speed_of_light)  # vypíše 299792458.0
```

**round**
Funkce, která zaokrouhlí číslo. Je součástí Pythonu, nic importovat nemusíme.
`round(1.41421, 2)` vrátí `1.41`, tedy číslo zaokrouhlené na 2 desetinná místa.

---

## Funkce

**Funkce**
Pojmenovaný nástroj, který něco udělá nebo spočítá. Hotové funkce za nás napsal někdo jiný (`print`, `forward`, `math.sqrt`), vlastní funkce si napíšeme sami. Funkci použijeme (zavoláme) tak, že napíšeme její název a za něj závorky: `forward(100)`, `print("Ahoj")`, `math.sqrt(16)`.

**Parametr (vstup funkce)**
Hodnota, kterou funkci předáme v závorkách. U `forward(100)` je parametrem `100`.
Funkce nemusí mít žádný parametr, pak píšeme jen prázdné závorky: `done()`.
Funkce může mít i víc parametrů, oddělujeme je čárkou: `print(a, b)`, `circle(50, 90)`, `round(1.41421, 2)`.

**Dva druhy chování funkcí**
Některé funkce něco **udělají**, mají nějaký efekt (říkáme mu vedlejší efekt): `forward(100)` nakreslí čáru, `print("Ahoj")` vypíše text.
Jiné funkce něco **spočítají** a výsledek vrátí: `math.sqrt(16)` vrátí `4.0`.
Funkce klidně může obojí: něco udělat i něco vrátit.

**Návratová hodnota (výstup funkce)**
Výsledek, který funkce vrátí. Uložíme ho do proměnné a pracujeme s ním dál.

```python
import math

odmocnina = math.sqrt(16)
dvojnasobek = odmocnina * 2
print(dvojnasobek)  # vypíše 8.0
```

Podobně jako v matematice: odmocnina ze 16 je 4. Vstupem je 16, výstupem 4.

**Zahozená návratová hodnota**
Když návratovou hodnotu neuložíme do proměnné ani nevypíšeme, zahodí se.

```python
import math

math.sqrt(16)
```

Program spuštěný ze souboru nevypíše nic. Funkce odmocninu spočítala, ale výsledek jsme nikam neuložili. Python přitom nehlásí žádnou chybu.
Pozor: v interaktivním režimu se `4.0` vypíše, protože interaktivní interpret vypisuje výsledky sám.

---

## Vlastní funkce

**Vlastní funkce**
Funkce, kterou si napíšeme sami. Hodí se, když stejný kus kódu potřebujeme v programu víckrát.

```python
from turtle import *

def pyramida():
    schod = 20
    for i in range(3):
        left(90)
        forward(schod)
        right(90)
        forward(schod)
    for i in range(3):
        right(90)
        forward(schod)
        left(90)
        forward(schod)

pyramida()
pyramida()

done()
```
Nakreslí dvě pyramidy vedle sebe.

**Definice funkce**
Funkci definujeme klíčovým slovem `def`, za ním napíšeme název funkce, závorky a dvojtečku: `def pyramida():`.
Definice funkci jen popíše, tedy řekne, jak se má chovat. Sama nic neprovede: program, který funkci jen definuje a nezavolá, nenakreslí nic.

**Tělo funkce**
Odsazené řádky pod `def`, podobně jako tělo cyklu. Tělo končí prvním řádkem, který už odsazený není. V těle funkce může být i cyklus.

**Volání funkce**
Funkci zavoláme tak, že napíšeme její název a za něj závorky: `pyramida()`. Při každém zavolání se provede celé tělo funkce. Funkci můžeme volat, kolikrát chceme.

**Operátor volání funkce**
Závorky za názvem funkce. Teprve ony funkci zavolají. Bez závorek (`pyramida`) se funkce nezavolá, nic se nestane a Python přitom nehlásí chybu.
Do závorek napíšeme vstup (parametr), pokud ho funkce má. Pokud ne, zůstanou prázdné, jako u `done()` nebo `pyramida()`.

**Parametr vlastní funkce**
Vstup vlastní funkce. V definici napíšeme do závorek název parametru. Při volání se hodnota ze závorek uloží do parametru a v těle funkce s ním pracujeme jako s proměnnou.

```python
from turtle import *

def ctverec(strana):
    for i in range(4):
        forward(strana)
        left(90)

ctverec(50)
ctverec(100)

done()
```
Při prvním volání má `strana` hodnotu 50, při druhém 100. Jedna šablona tak nakreslí čtverce různých velikostí.

**Hlavička funkce**
První řádek definice funkce: klíčové slovo `def`, název funkce, v závorkách parametry a na konci dvojtečka. Například `def ctverec(strana):`.

**Dokumentace funkce**
Text ve trojitých uvozovkách hned pod hlavičkou. Popisuje, co funkce dělá. U želvích funkcí také píšeme, kde želva začíná a kde skončí. VS Code dokumentaci ukáže, když najedeš myší na název funkce. Kdo funkci používá, nemusí číst její tělo.

```python
def domecek(sirka):
    """
    Nakreslí domeček se střechou, strana střechy je stejně dlouhá jako šířka.
    Začíná v levém dolním rohu, želva míří doprava.
    Skončí v pravém dolním rohu, želva míří doprava.
    """
    ...
```

**Parametr existuje jen uvnitř funkce**
Mimo funkci parametr neexistuje:

```python
from turtle import *

def ctverec(strana):
    for i in range(4):
        forward(strana)
        left(90)

ctverec(50)
print(strana)
```
Nakreslí čtverec a pak skončí chybou:

```
NameError: name 'strana' is not defined
```

**Nejdřív definice, pak volání**
Program se provádí shora dolů. Když funkci zavoláme dřív, než je definovaná, skončí to chybou:

```
NameError: name 'pyramida' is not defined
```

**Proč vlastní funkce**
Když chceš na vrchol každé pyramidy vlajku, bez funkce ji musíš vložit do kódu tolikrát, kolik je pyramid. S funkcí ji přidáš jednou do těla funkce a mají ji všechny pyramidy.

**Návratová hodnota vlastní funkce (return)**
Vlastní funkce vrátí hodnotu příkazem `return`. Hodnota se předá ven tomu, kdo funkci zavolal: můžeme ji uložit do proměnné a dál s ní počítat, stejně jako s výsledkem `math.sqrt`.

```python
from scipy.constants import speed_of_light

def cas_signalu(vzdalenost_km):
    rychlost_svetla = speed_of_light / 1000  # z m/s na km/s
    sekundy = vzdalenost_km / rychlost_svetla
    hodiny = sekundy / 3600
    return hodiny

voyager = cas_signalu(25_900_000_000)
print(2 * voyager)  # signál tam a zpátky: vypíše asi 48 hodin
```

**return a print**
`print` výsledek jen **ukáže** na obrazovce. `return` ho **předá** ven z funkce. S výsledkem, který funkce jen vypsala, už dál počítat nejde:

```python
from scipy.constants import speed_of_light

def cas_signalu(vzdalenost_km):
    rychlost_svetla = speed_of_light / 1000  # z m/s na km/s
    sekundy = vzdalenost_km / rychlost_svetla
    hodiny = sekundy / 3600
    print(hodiny)

voyager = cas_signalu(25_900_000_000)  # vypíše 23.99...
print(2 * voyager)                     # chyba
```

**Funkce bez return**
Funkce, která nemá `return`, nic nevrací. Přesněji: vrací zvláštní hodnotu `None`, která znamená „nic“. V předchozím příkladu je proto ve `voyager` uloženo `None` a násobení skončí chybou:

```
TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'
```

**Vedlejší efekt**
Všechno, co funkce udělá kromě vrácení hodnoty: vypíše text, nakreslí čáru, změní barvu želvy.
U želvích funkcí je vedlejší efekt jejich úkolem: `domecek()` má nakreslit domeček.
U funkce, která má za úkol něco **spočítat**, je výstupem jen návratová hodnota a vedlejší efekt nechceme.

Pravidlo: funkce, která má za úkol něco spočítat, nic nevypisuje. Výsledek vypíšeme až mimo funkci, třeba když si funkci zkoušíme:

```python
def cena_s_dph(cena_bez_dph):
    dph = cena_bez_dph * 21 / 100
    cena = cena_bez_dph + dph
    return cena

print(cena_s_dph(100))  # zkouška mimo funkci: vypíše 121.0
```

**Více parametrů**
Vlastní funkce může mít víc parametrů. V hlavičce i při volání je oddělujeme čárkou. Tady je sazba DPH druhým parametrem a zapisujeme ji v procentech:

```python
def cena_s_dph(cena_bez_dph, sazba_dph):
    dph = cena_bez_dph * sazba_dph / 100
    cena = cena_bez_dph + dph
    return cena

print(cena_s_dph(250, 21))  # vypíše 302.5
print(cena_s_dph(250, 25))  # vypíše 312.5
```

**Pořadí parametrů**
Hodnoty se do parametrů přiřadí **podle pořadí**, ne podle názvu: první hodnota do prvního parametru, druhá do druhého.
Když pořadí prohodíme, Python nehlásí žádnou chybu, jen je výsledek špatně:

```python
print(cena_s_dph(25, 250))  # vypíše 87.5, cena je 25 a sazba 250 %
```

**Funkce volá funkci**
V těle funkce můžeme zavolat jinou funkci a použít její návratovou hodnotu. Co už jedna funkce umí spočítat, nemusíme v druhé počítat znovu.

```python
from scipy.constants import speed_of_light

def cas_signalu(vzdalenost_km):
    rychlost_svetla = speed_of_light / 1000  # z m/s na km/s
    sekundy = vzdalenost_km / rychlost_svetla
    hodiny = sekundy / 3600
    return hodiny

def cas_odpovedi(vzdalenost_km, zpracovani_h):
    tam = cas_signalu(vzdalenost_km)
    tam_a_zpet = tam * 2
    celkem = tam_a_zpet + zpracovani_h
    return celkem

print(cas_odpovedi(25_900_000_000, 1))  # vypíše asi 49 hodin
```
Funkce `cas_odpovedi` spočítá, za jak dlouho přijde od Voyageru odpověď: signál tam, zpracování na sondě (tady 1 hodina) a signál zpátky.

---

## Naše nářadí

Jsme tesaři, kteří staví dřevostavbu (program). Každý pojem je nástroj a budou postupně přibývat.

- **kladivo a hřebíky**: lineární provádění, hřebík po hřebíku, příkaz po příkazu
- **tesařská tužka**: proměnná, poznamenám si míru a pak ji používám
- **hřebíkovačka**: cyklus, stejná akce mnohokrát, rychle a bez únavy
- **krabička s nářadím**: modul (knihovna), sada hotových nástrojů, které za nás vyrobil někdo jiný; než je použijeme, krabičku si přineseme (import)
- **šablona**: vlastní funkce, nástroj, který si vyrobím sám; vyrobím ji jednou a podle ní pak udělám libovolně mnoho stejných kusů; když šablonu upravím, mají úpravu všechny další kusy