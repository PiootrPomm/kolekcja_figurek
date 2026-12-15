import pytest
from kolekcja.figurka import Figurka
from kolekcja.frakcje import Frakcja
from kolekcja.statusy import Status
from kolekcja.wyjatki import ZlaNazwaFrakcji

def test_poprawna_figurka():
    f = Figurka("Suladan", [Frakcja.HARAD])
    assert f.nazwa == "Suladan"
    assert f.frakcje == {Frakcja.HARAD}
    assert f.statusy.lacznie() == 0

def test_pusta_lista_zglasza_blad():
    with pytest.raises(ZlaNazwaFrakcji):
        Figurka("Suladan", [])

def test_za_duzo_frakcji_zglasza_blad():
    with pytest.raises(ZlaNazwaFrakcji):
        Figurka("Suladan", [Frakcja.HARAD, Frakcja.MORDOR, Frakcja.ISENGARD])

def test_zly_element_we_frakcji():
    with pytest.raises(ZlaNazwaFrakcji):
        Figurka("Suladan", ["Harad"])

def test_liczniki_w_figurce_dzialaja():
    f = Figurka("Suladan", [Frakcja.HARAD])
    f.statusy.dodaj(Status.POMALOWANA, 3)
    assert f.statusy.lacznie() == 3