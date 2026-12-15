import pytest
from kolekcja.statusy import Status
from kolekcja.wyjatki import NieznanyStatus #NiemozliwyStatus

def test_tekst_na_status():
    fr = Status("Podkladowana")
    assert fr == Status.PODKLADOWANA


def test_czy_zglasza_zly_status():
    with pytest.raises(NieznanyStatus):
        Status.z_tekstu("Rozowa")

def test_czy_przyjmuje_dobry_status():
    wynik = Status.z_tekstu("Podkladowana")
    assert wynik == Status.PODKLADOWANA

#def test_czy_możliwa_zmiana_statusu():
