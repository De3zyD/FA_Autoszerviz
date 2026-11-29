import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from FA_szerviz import FA_Auto, FA_mentes, FA_betoltes


class FA_Alkalmazas:
    def __init__(self, root):
        self.root = root
        self.autok = FA_betoltes()

        root.title("FA Autószerviz nyilvántartó")
        root.geometry("950x600")
        root.configure(bg="#e8edf2")

        tk.Label(
            root,
            text="Autószerviz nyilvántartó",
            font=("Arial", 24, "bold"),
            bg="#e8edf2"
        ).pack(pady=15)

        keret = tk.Frame(root, bg="#e8edf2")
        keret.pack(pady=10)

        mezok = ["Rendszám", "Márka", "Modell", "Dátum", "Szerviz"]
        self.bevitelek = []

        for i, mezo in enumerate(mezok):
            tk.Label(keret, text=mezo, bg="#e8edf2").grid(
                row=i, column=0, padx=10, pady=5
            )

            bevitel = tk.Entry(keret, width=35)
            bevitel.grid(row=i, column=1, padx=10, pady=5)
            self.bevitelek.append(bevitel)

        self.bevitelek[3].insert(
            0, datetime.now().strftime("%Y-%m-%d")
        )

        gombok = tk.Frame(root, bg="#e8edf2")
        gombok.pack(pady=10)

        tk.Button(
            gombok, text="Hozzáadás",
            command=self.hozzaadas, width=15
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            gombok, text="Törlés",
            command=self.torles, width=15
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            gombok, text="Keresés",
            command=self.kereses, width=15
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            gombok, text="Összes autó",
            command=self.frissites, width=15
        ).grid(row=0, column=3, padx=5)

        oszlopok = (
            "rendszam", "marka", "modell", "datum", "szerviz"
        )

        self.tabla = ttk.Treeview(
            root, columns=oszlopok, show="headings", height=12
        )

        for oszlop, nev in zip(oszlopok, mezok):
            self.tabla.heading(oszlop, text=nev)
            self.tabla.column(oszlop, width=170)

        self.tabla.pack(padx=15, pady=10, fill="both", expand=True)

        self.frissites()

    def hozzaadas(self):
        adatok = [mezo.get().strip() for mezo in self.bevitelek]

        if not all(adatok):
            messagebox.showwarning("Hiba", "Minden mezőt tölts ki!")
            return

        try:
            datum = datetime.strptime(adatok[3], "%Y-%m-%d")
            adatok[3] = datum.strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Hiba", "Helyes dátum: ÉÉÉÉ-HH-NN")
            return

        self.autok.append(FA_Auto(*adatok))
        FA_mentes(self.autok)
        self.frissites()

        for mezo in self.bevitelek:
            mezo.delete(0, tk.END)

        self.bevitelek[3].insert(
            0, datetime.now().strftime("%Y-%m-%d")
        )

        messagebox.showinfo("Siker", "Az autó rögzítve!")

    def torles(self):
        kijelolt = self.tabla.selection()

        if not kijelolt:
            messagebox.showwarning("Hiba", "Válassz ki egy autót!")
            return

        if messagebox.askyesno("Törlés", "Biztosan törlöd?"):
            indexek = sorted(
                [int(elem) for elem in kijelolt],
                reverse=True
            )

            for index in indexek:
                del self.autok[index]

            FA_mentes(self.autok)
            self.frissites()

    def kereses(self):
        rendszam = self.bevitelek[0].get().strip().lower()

        if not rendszam:
            messagebox.showwarning("Keresés", "Adj meg egy rendszámot!")
            return

        self.frissites(rendszam)

    def frissites(self, keresett=""):
        for elem in self.tabla.get_children():
            self.tabla.delete(elem)

        for i, auto in enumerate(self.autok):
            if keresett in auto.rendszam.lower():
                self.tabla.insert(
                    "", tk.END, iid=str(i),
                    values=(
                        auto.rendszam,
                        auto.marka,
                        auto.modell,
                        auto.datum,
                        auto.szerviz
                    )
                )


root = tk.Tk()
app = FA_Alkalmazas(root)
root.mainloop()