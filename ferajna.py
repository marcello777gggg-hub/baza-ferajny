class Magazyn:
    def __init__(self):
        self.produkty = {}

    def dodaj_produkt(self, nazwa, ilosc):
        if nazwa in self.produkty:
            self.produkty[nazwa] += ilosc
        else:
            self.produkty[nazwa] = ilosc
        print(f"Dodano {ilosc} szt. produktu '{nazwa}'.")

    def usun_produkt(self, nazwa, ilosc):
        if nazwa not in self.produkty:
            print("Taki produkt nie istnieje w magazynie.")
            return

        if self.produkty[nazwa] < ilosc:
            print("Za mało produktu w magazynie.")
            return

        self.produkty[nazwa] -= ilosc
        if self.produkty[nazwa] == 0:
            del self.produkty[nazwa]

        print(f"Usunięto {ilosc} szt. produktu '{nazwa}'.")

    def pokaz_stan(self):
        if not self.produkty:
            print("Magazyn jest pusty.")
            return

        print("\nStan magazynu:")
        for nazwa, ilosc in self.produkty.items():
            print(f"- {nazwa}: {ilosc} szt.")
        print()


def menu():
    magazyn = Magazyn()

    while True:
        print("1. Dodaj produkt")
        print("2. Usuń produkt")
        print("3. Pokaż stan magazynu")
        print("4. Wyjście")

        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            nazwa = input("Nazwa produktu: ")
            ilosc = int(input("Ilość: "))
            magazyn.dodaj_produkt(nazwa, ilosc)

        elif wybor == "2":
            nazwa = input("Nazwa produktu: ")
            ilosc = int(input("Ilość: "))
            magazyn.usun_produkt(nazwa, ilosc)

        elif wybor == "3":
            magazyn.pokaz_stan()

        elif wybor == "4":
            print("Zamykanie programu.")
            break

        else:
            print("Nieprawidłowa opcja.")


menu()
