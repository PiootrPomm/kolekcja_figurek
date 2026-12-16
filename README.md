# kolekcja_figurek
Jest to repozytorium z projektem menadżera kolekcji figurek do gry bitewnej Middle-Earth Strategy Battle Game. Główną funkcją będzie zbieranie i zapisywanie informacji na temat ilości posiadanych modeli i ich pomalowania z potencjalnym rozwinięciem do funkcji army buildera.

## Funkcje (wersja 0.1.0)

- dodawanie jednostek (nazwa i jedna lub dwie frakcje),
- dodawanie i usuwanie sztuk w czterech statusach: niegotowa, złożona, podkładowana, pomalowana,
- podgląd jednostki: frakcje, liczba sztuk w każdym statusie i liczba łączna,
- walidacja danych (zła liczba sztuk, nieznana frakcja, nieznany status) z czytelnymi komunikatami.

**Ograniczenie:** w tej wersji dane są przechowywane tylko w pamięci i znikają po zamknięciu programu. Zapis i odczyt z pliku JSON, wyszukiwanie i filtrowanie planowane są na kolejne wersje.

## Platforma i wymagania

- Windows, Python 3.13,
- biblioteki z pliku `requirements.txt` (`pytest`).

## Instalacja i uruchomienie

Z paczki wydania (GitHub Releases, plik `kolekcja_figurek-vX.Y.Z.zip`):

1. Rozpakuj archiwum do dowolnego folderu i otwórz w nim terminal.
2. (Zalecane) utwórz środowisko wirtualne: `python -m venv .venv`, a następnie `.venv\Scripts\Activate.ps1` (PowerShell).
3. Zainstaluj zależności: `pip install -r requirements.txt`.
4. Uruchom program: `python main.py`.

Z repozytorium: `git clone https://github.com/PiootrPomm/kolekcja_figurek.git`, a dalej kroki 2-4.

## Uruchomienie testów

W głównym folderze projektu: `python -m pytest`

Testy uruchamiają się też automatycznie w GitHub Actions po każdym pushu do gałęzi `main`.

## Wydania

Wydanie powstaje automatycznie po wypchnięciu tagu w formacie `vX.Y.Z` (workflow `.github/workflows/wydanie.yml`). Pipeline buduje archiwum zip z numerem wersji w nazwie i publikuje je w GitHub Releases.

## Diagram klas

```mermaid
classDiagram
    class Figurka {
        +nazwa
        +frakcje
        +statusy
    }
    class LicznikStatusow {
        -_liczniki
        +dodaj(status, ile)
        +usun(status, ile)
        +ile(status)
        +lacznie()
    }
    class Status {
        <<enumeration>>
        NIEGOTOWA
        ZLOZONA
        PODKLADOWANA
        POMALOWANA
        +z_tekstu(tekst)
    }
    class Frakcja {
        <<enumeration>>
        GONDOR
        ROHAN
        RIVENDELL
        MORDOR
        ISENGARD
        HARAD
        +z_tekstu(tekst)
    }
    class BladFigurki
    class NiepoprawnaLiczbaFigurek
    class ZlaNazwaFrakcji
    class NiemozliwyStatus
    class NieznanyStatus

    Figurka *-- LicznikStatusow : zawiera
    Figurka --> Frakcja : 1 do 2 frakcji
    LicznikStatusow --> Status : liczniki wg statusu
    BladFigurki <|-- NiepoprawnaLiczbaFigurek
    BladFigurki <|-- ZlaNazwaFrakcji
    BladFigurki <|-- NiemozliwyStatus
    BladFigurki <|-- NieznanyStatus
```

## Mapa koncepcji obiektowych

| Koncepcja | Klasy i pliki | Uzasadnienie |
|---|---|---|
| Hermetyzacja | `LicznikStatusow` (`kolekcja/liczniki_statusow.py`) | Słownik z licznikami jest prywatny (`_liczniki`), a zmienia się go tylko przez `dodaj` i `usun`, które najpierw sprawdzają reguły (liczba większa od zera, nie można zejść poniżej zera). Łączna liczba jest liczona z sumy liczników, więc nie może się rozjechać. |
| Kompozycja | `Figurka` (`kolekcja/figurka.py`) zawiera `LicznikStatusow` | Pozycja kolekcji ma własny licznik sztuk w statusach, tworzony w jej konstruktorze. Dzięki temu logika liczenia jest w jednym miejscu, a figurka jej nie powiela. |
| Obsługa błędów | `kolekcja/wyjatki.py`, użycie w `LicznikStatusow`, `Figurka`, `Frakcja`, `Status`, `main.py` | Własne wyjątki opisują błędy domeny, a wspólna klasa bazowa `BladFigurki` pozwala menu w `main.py` złapać je jednym `except`, bez przerywania programu. |
| Dziedziczenie | `BladFigurki` i cztery klasy pochodne (`kolekcja/wyjatki.py`) | Hierarchia wyjątków pozwala łapać wszystkie błędy projektu wspólnym typem bazowym, a jednocześnie rozróżniać ich rodzaje. |

## Rejestr użycia LLM

| Plik / fragment | Narzędzie | Do czego użyto i jak zweryfikowano |
|---|---|---|
| `.gitignore` | Claude | Doradztwo: podpowiedź, jakie wpisy są potrzebne dla Pythona i VS Code (`__pycache__/`, `*.pyc`, `.venv/`, `.vscode/`, `.pytest_cache/`). Plik napisany samodzielnie. Sprawdzono, że `git status` nie pokazuje tych plików. |
| `kolekcja/__init__.py` | Claude | Doradztwo: wyjaśnienie, czym jest pakiet i po co jest ten plik, oraz podpowiedź struktury katalogów. Plik utworzony samodzielnie (pusty). |
| `requirements.txt` | Claude | Doradztwo: wyjaśnienie różnicy między samym `pytest` a pełnym `pip freeze`. Decyzję podjąłem i plik utworzyłem samodzielnie. Sprawdzono przez `pip install -r requirements.txt`. |
| `kolekcja/figurka.py`, klasa `Figurka` | Claude | Doradztwo: wyjaśnienie budowy klasy i konstruktora na abstrakcyjnym przykładzie. Kod napisany samodzielnie. |
| `tests/test_figurka.py` | Claude | Doradztwo: wyjaśnienie budowy testu pytest na przykładzie. Test napisany samodzielnie.|
| `.github/workflows/testy.yml` | Claude | Szkielet workflow wygenerowany przez Claude i użyty bez zmian (wyzwalacz push do `main`, Python 3.13, instalacja z `requirements.txt`, `python -m pytest`). Zweryfikowano: pipeline w zakładce Actions przeszedł na zielono. |
| `README.md`, ten rejestr | Claude | Doradztwo: wyjaśnienie formatu rejestru; treść tabeli przygotowana z pomocą Claude i sprawdzona przeze mnie. |
| `.github/workflows/wydanie.yml` | Claude | Doradztwo: wskazywanie błędów w składni YAML i podpowiedź klocków (`softprops/action-gh-release`, zmienna `github.ref_name`, uprawnienie `contents: write`). Plik złożyłem samodzielnie. Zweryfikowano próbnym tagiem `v0.0.1`: pipeline przeszedł, wydanie powstało z paczką zbudowaną przez pipeline. |
| `kolekcja/wyjatki.py` | Claude | Doradztwo: wyjaśnienie, czym jest klasa `Exception`, jak działa dziedziczenie wyjątków i gdzie stosuje się `raise`. Hierarchię (`BladFigurki` i trzy klasy pochodne) zaprojektowałem i napisałem samodzielnie. |
| `tests/test_wyjatki.py` | Claude | Doradztwo: wyjaśnienie różnicy między `issubclass` a `pytest.raises` oraz uwagi do składni importu i nazw testów. Testy napisałem samodzielnie.  |
| `kolekcja/frakcje.py` | Claude | Doradztwo: wyjaśnienie, czym jest `Enum` oraz `@classmethod`, wskazanie błędu w metodzie `z_tekstu` (zwracanie tekstu zamiast elementu Enuma). Klasę `Frakcja` z listą frakcji i metodę napisałem samodzielnie. |
| `tests/test_frakcje.py` | Claude | Doradztwo: wyjaśnienie różnicy między `raise` w teście a wywołaniem kodu w bloku `pytest.raises`, uwagi do budowy testów i nazw. Testy napisałem samodzielnie. |
| `kolekcja/statusy.py` | Claude | Doradztwo: dokładne wyjaśnienie `Enum`, wskazanie błędów składni (nazwa i wartość elementu, wyjątek w `z_tekstu`). Klasę `Status` i metodę `z_tekstu` napisałem samodzielnie. Sprawdzono przez `python -m pytest`, w tym przez celowe zepsucie metody, po którym testy zrobiły się czerwone. |
| `tests/test_statusy.py` | Claude | Doradztwo: uwagi do nazw testów i do asercji. Jedną funkcję testową (`test_czy_przyjmuje_dobry_status`) wygenerował Claude, pozostałe testy napisałem samodzielnie. |
| `kolekcja/wyjatki.py`, klasa `NieznanyStatus` | Claude | Doradztwo: podpowiedź, żeby oddzielić wyjątek dla nieznanego statusu od `NiemozliwyStatus` (niemożliwa zmiana). Klasę dopisałem samodzielnie. |
| `tests/test_wyjatki.py`, `test_nieznany_status` | Claude | Test dopisałem samodzielnie według wzoru z poprzednich testów hierarchii. |
| `kolekcja/liczniki_statusow.py`, klasa `LicznikStatusow` | Claude | Doradztwo: wyjaśnienie hermetyzacji, prywatnego słownika i zasady "najpierw sprawdź, potem zmień"; wskazanie błędów w `usun` (przypisanie w warunku) i `lacznie` (zły start sumy, brak `return`). Klasę napisałem samodzielnie.|
| `tests/test_liczniki_statusow.py` | Claude | Doradztwo: wyjaśnienie testów brzegowych i błędnych; wskazanie błędów (zła metoda w teście `lacznie`). Testy napisałem samodzielnie. |
| `kolekcja/figurka.py`, klasa `Figurka` | Claude | Doradztwo: wyjaśnienie budowy klasy i konstruktora, uwagi do projektu (zbiór frakcji, kompozycja z `LicznikStatusow`, walidacja frakcji), wskazanie brakującego importu `Frakcja`, niespójnych nazw pól i zbędnego parametru konstruktora. Klasę napisałem samodzielnie.|
| `tests/test_figurka.py` | Claude | Doradztwo: wyjaśnienie budowy testów, `pytest.raises` i testów przypadków błędnych; wskazanie błędów (zły argument w wywołaniu konstruktora, brak nawiasów przy `lacznie`, zbyt słaby test elementu niebędącego `Frakcja`). Testy napisałem samodzielnie. |
| `main.py` | Claude | Doradztwo: wyjaśnienie struktury menu, pętli `while`, obsługi błędów przez `try/except` i zamiany wpisu z klawiatury na liczbę; wskazanie błędów (porównywanie tekstu z liczbą, `print` bez nawiasów, `return` zamiast `raise` w `wczytaj_status`). Kod napisałem samodzielnie. Sprawdzono ręcznie, uruchamiając program i przechodząc wszystkie opcje menu. |