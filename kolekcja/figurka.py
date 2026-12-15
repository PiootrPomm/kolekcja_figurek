from kolekcja.wyjatki import ZlaNazwaFrakcji 
from kolekcja.liczniki_statusow import LicznikStatusow
from kolekcja.frakcje import Frakcja

class Figurka:
    def __init__(self, nazwa, frakcje):
        if not frakcje or len(frakcje) > 2:
            raise ZlaNazwaFrakcji("Figurka musi należeć do jednej lub dwóch frakcji")

        for f in frakcje:
            if not isinstance(f, Frakcja):
                raise ZlaNazwaFrakcji("Niepoprawny typ frakcji: " + repr(f))
        
        self.nazwa = nazwa
        self.frakcje = set(frakcje)
        self.statusy = LicznikStatusow()

