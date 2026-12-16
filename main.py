from kolekcja.figurka import Figurka
from kolekcja.frakcje import Frakcja
from kolekcja.statusy import Status
from kolekcja.wyjatki import BladFigurki, NieznanyStatus

def wczytaj_liczbe():
    liczba = input("Podaj liczbę figurek o konkretnym statusie: ")
    return int(liczba)

def wczytaj_frakcje():
    print("Dostępne frakcje: \n")
    for g in Frakcja:
        print("-", g.value)
    wpis = input("Podaj jedną lub dwie frakcje do której należy figurka. Frakcje oddziel przecinkiem: ")
    czesci = wpis.split(",") 

    kawalki = []
    for element in czesci:
        czyszczenie_napisu = element.strip()
        if czyszczenie_napisu != "":
            kawalki.append(czyszczenie_napisu)

    frakcje = []
    for nazwa in kawalki:
        obiekt_frakcji = Frakcja.z_tekstu(nazwa)
        frakcje.append(obiekt_frakcji)
    return frakcje

def wczytaj_status():
    for i, s in enumerate(Status, 1):
        print(i, s.value)
    numer = int(input("Wybierz numer: "))
    if numer > 0 and numer <= len(Status):
        return list(Status)[numer - 1]
    raise NieznanyStatus("Nie ma takiego statusu: ")

def dodaj_jednostke(jednostki):
    nazwa = input("Podaj nazwę jednostki: ")
    if nazwa in jednostki:
        print("ta jednostka już istnieje")
        return
    frakcje = wczytaj_frakcje()

    jednostki[nazwa] = Figurka(nazwa, frakcje)
    print("Dodano ", nazwa, "\n")

def wybierz_jednostke(jednostki):
    rodzaj = input("Podaj nazwę jednostki: ")
    figurka = jednostki.get(rodzaj)
    if figurka is None:
        print("Nie dodałeś takiej jednostki")
        return 
    return figurka

def dodaj_sztuki(jednostki):
    figurka = wybierz_jednostke(jednostki)
    if figurka is None:
        return
    status = wczytaj_status()
    liczba = wczytaj_liczbe()
    figurka.statusy.dodaj(status, liczba)
    print("Dodano ", liczba, " ", figurka.nazwa, "\n")
def usun_sztuki(jednostki):
    figurka = wybierz_jednostke(jednostki)
    if figurka is None:
        return
    status = wczytaj_status()
    liczba = wczytaj_liczbe()
    figurka.statusy.usun(status, liczba)

def pokaz_jednostke(jednostki):
    figurka = wybierz_jednostke(jednostki)
    if figurka is None:
        return
    print(figurka.nazwa)
    print("Frakcje: ")
    for f in figurka.frakcje:
        print(f.value)
    print("Liczba jednostek o danym statusie: \n")
    for status in Status:
        print(status.value + ":", figurka.statusy.ile(status))
    print("Łącznie: ", figurka.statusy.lacznie())  
    print("\n")      


def main():
    jednostki = {}
    while True:
        print("1. Dodaj figurkę")
        print("2. Pokaż figurkę")
        print("3. Dodaj liczbę figurek")
        print("4. Usuń liczbę figurek")
        print("5. Wyjście")
        
        try: 
            wybor = int(input("Wybierz opcję: "))
            if wybor == 1:
                dodaj_jednostke(jednostki)
            elif wybor == 2:
                pokaz_jednostke(jednostki)
            elif wybor == 3:
                dodaj_sztuki(jednostki)
            elif wybor == 4:
                usun_sztuki(jednostki)
            elif wybor == 5:
                break
            else:
                print("Nie ma takiej opcji.")
        except (BladFigurki, ValueError) as e:
            print(e)

if __name__ == "__main__":
    main()