import csv
from pathlib import Path

FA_fajl = Path(__file__).with_name("autok.csv")


class FA_Auto:
    def __init__(self, rendszam, marka, modell, datum, szerviz):
        self.rendszam = rendszam
        self.marka = marka
        self.modell = modell
        self.datum = datum
        self.szerviz = szerviz


def FA_mentes(autok):
    with open(FA_fajl, "w", newline="", encoding="utf-8") as fajl:
        iro = csv.writer(fajl)
        for auto in autok:
            iro.writerow([
                auto.rendszam,
                auto.marka,
                auto.modell,
                auto.datum,
                auto.szerviz
            ])


def FA_betoltes():
    autok = []

    if FA_fajl.exists():
        with open(FA_fajl, "r", encoding="utf-8") as fajl:
            olvaso = csv.reader(fajl)
            for sor in olvaso:
                if len(sor) == 5:
                    autok.append(FA_Auto(*sor))

    return autok