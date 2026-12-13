import pytest
from kolekcja.wyjatki import  BladFigurki, NiepoprawnaLiczbaFigurek, ZlaNazwaFrakcji, NiemozliwyStatus


def test_niepoprawna_liczba_figurek():
    with pytest.raises(BladFigurki):
        raise NiepoprawnaLiczbaFigurek("Niepoprawna liczba figurek.")

def test_zla_nazwa_frakcji():
    with pytest.raises(BladFigurki):
        raise ZlaNazwaFrakcji("Zła nazwa frakcji")

def test_niemozliwy_status():
    with pytest.raises(BladFigurki):
        raise NiemozliwyStatus("Niemożliwy status")

    