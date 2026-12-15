from enum import Enum
from kolekcja.wyjatki import NiemozliwyStatus, NieznanyStatus

class Status(Enum):
    NIEGOTOWA = "Niegotowa"
    ZLOZONA = "Zlozona"
    PODKLADOWANA = "Podkladowana"
    POMALOWANA = "Pomalowana"

    @classmethod
    def z_tekstu(cls, tekst):
        try:
            return cls(tekst)
        except ValueError:
            raise NieznanyStatus("Nie ma takiego statusu: " + tekst)

    