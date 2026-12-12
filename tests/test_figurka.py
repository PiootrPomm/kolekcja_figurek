from kolekcja.figurka import Figurka

def test_dodanie_figurki():
    f = Figurka("Suladan", "Harad", 1)
    assert f.nazwa == "Suladan"
    assert f.frakcja == "Harad"
    assert f.liczba == 1