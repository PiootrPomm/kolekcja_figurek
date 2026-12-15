
from kolekcja.wyjatki import NiepoprawnaLiczbaFigurek
from kolekcja.statusy import Status

class LicznikStatusow():
    def __init__(self):
        self._liczniki = {}
        for status in Status:
            self._liczniki[status] = 0

    def dodaj(self, status, ile):
        if ile <= 0:
            raise NiepoprawnaLiczbaFigurek("Aby dodać figurki musisz dodać co najmniej 1")
        self._liczniki[status] += ile

    def usun(self, status, ile):
        if ile <= 0:
            raise NiepoprawnaLiczbaFigurek("Aby odjąć figurki musisz odjąć co najmniej 1")
        if self._liczniki[status] < ile:
            raise NiepoprawnaLiczbaFigurek("Liczba figurek po odjęciu nie może być mniejsza od zera")
        self._liczniki[status] -= ile

    def ile(self, status):
        return self._liczniki[status]

    def lacznie(self):
        suma = 0
        for status in Status:
            suma += self._liczniki[status]
        return suma
