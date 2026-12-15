import pytest

from kolekcja.statusy import Status
from kolekcja.wyjatki import NiepoprawnaLiczbaFigurek
from kolekcja.liczniki_statusow import LicznikStatusow

def test_usuniecie_wiecej_niz_jest():
    s = LicznikStatusow()
    with pytest.raises(NiepoprawnaLiczbaFigurek):
        s.usun(Status.NIEGOTOWA, 1)

def test_usuniecie_tyle_samo_ile_jest():
    s = LicznikStatusow()
    s.dodaj(Status.NIEGOTOWA, 3)
    s.usun(Status.NIEGOTOWA, 3)
    assert s.ile(Status.NIEGOTOWA) == 0

def test_dzialajaca_funkcja_usun():
    s = LicznikStatusow()
    with pytest.raises(NiepoprawnaLiczbaFigurek):
        s.usun(Status.NIEGOTOWA, -1)

def test_dzialajaca_funkcja_dodaj():
    s = LicznikStatusow()
    with pytest.raises(NiepoprawnaLiczbaFigurek):
        s.dodaj(Status.NIEGOTOWA, -1)

def test_funkcji_lacznie():
    s = LicznikStatusow()
    s.dodaj(Status.PODKLADOWANA, 3)
    s.dodaj(Status.NIEGOTOWA, 2)
    assert s.lacznie() == 5

def test_nowy_licznik_ma_same_zera():
    s = LicznikStatusow()
    for status in Status:
        assert s.ile(status) == 0
    assert s.lacznie() == 0