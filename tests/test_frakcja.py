import pytest
from kolekcja.frakcje import Frakcja
from kolekcja.wyjatki import ZlaNazwaFrakcji

def test_tekst_na_nazwa_frakcji():
    fr = Frakcja("Harad")
    assert fr == Frakcja.HARAD


def test_czy_podano_dobra_nazwe_frakcji():
    with pytest.raises(ZlaNazwaFrakcji):
        Frakcja.z_tekstu("Harrad")

