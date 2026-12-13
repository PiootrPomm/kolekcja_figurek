from enum import Enum
from kolekcja.wyjatki import ZlaNazwaFrakcji

class Frakcja(Enum):
    GONDOR = "Gondor"
    ROHAN = "Rohan"
    RIVENDELL = "Rivendell"
    MORDOR = "Mordor"
    ISENGARD = "Isengard"
    HARAD = "Harad"

    @classmethod
    def z_tekstu(cls, tekst):
        try:
            return cls(tekst)
        except ValueError:
            raise ZlaNazwaFrakcji("Nie ma takiej frakcji: " + tekst)