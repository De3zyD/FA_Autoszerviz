# Autószerviz-nyilvántartó

## Hallgató

- Név: Fehér Ádám
- Neptun-kód: F3KZ7U
- Tantárgy: Szkript nyelvek

## Feladat leírása

A program egy grafikus felülettel rendelkező autószerviz-nyilvántartó alkalmazás. Lehetőséget biztosít a gépjárművek rendszámának, márkájának, modelljének, szervizelési dátumának és az elvégzett szervizmunkának a rögzítésére.

A programban lehetőség van az adatok hozzáadására, törlésére, keresésére és megjelenítésére. Az adatok automatikusan CSV-fájlba kerülnek mentésre, így a program bezárása után is megmaradnak.

## Felhasznált modulok

### Tanult modul: csv

- csv.reader() – adatok beolvasása.
- csv.writer() – adatok fájlba írása.
- writerow() – egy adatsor mentése.

### Bemutatandó modul: datetime

- datetime.now() – aktuális dátum és idő lekérése.
- datetime.strptime() – szöveges dátum feldolgozása.
- strftime() – dátum megfelelő formátumra alakítása.

### Grafikus modul: tkinter

- Tk() – alapablak létrehozása.
- Label() – feliratok megjelenítése.
- Entry() – adatbeviteli mezők létrehozása.
- Button() – nyomógombok létrehozása.
- Frame() – grafikus elemek csoportosítása.
- ttk.Treeview() – táblázatos megjelenítés.
- messagebox – üzenetablakok megjelenítése.

### Pathlib modul

- Path() – fájl elérési útjának kezelése.
- with_name() – adatfájl helyének meghatározása.
- exists() – fájl létezésének ellenőrzése.

## Saját modul

FA_szerviz.py

## Saját függvények

- FA_mentes() – gépjárművek adatainak mentése.
- FA_betoltes() – elmentett adatok betöltése.

## Saját osztályok

- FA_Auto – a gépjárművek adatainak tárolása.
- FA_Alkalmazas – a grafikus felület és az alkalmazás működésének kezelése.

## Eseménykezelés

A program a nyomógombokra kattintás eseményeit kezeli. A gombokhoz hozzáadási, törlési, keresési és frissítési műveletek tartoznak.

## Fájlkezelés

A program az autok.csv fájlban tárolja a gépjárművek adatait.

## Program indítása

Az alkalmazás futtatásához Python 3 és a Tkinter modul szükséges. A felhasznált modulok a Python szabványos könyvtárának részei, külön pip telepítés nem szükséges.

Indítási parancs:

`python main.py`

Indítófájl: main.py

Alapablak: root

Programváltozó: app