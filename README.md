# kolekcja_figurek
Jest to repozytorium z projektem menadżera kolekcji figurek do gry bitewnej Middle-Earth Strategy Battle Game. Główną funkcją będzie zbieranie i zapisywanie informacji na temat ilości posiadanych modeli i ich pomalowania z potencjalnym rozwinięciem do funkcji army buildera.



## Rejestr użycia LLM

| Plik / fragment | Narzędzie | Do czego użyto i jak zweryfikowano |
|---|---|---|
| `.gitignore` | Claude | Doradztwo: podpowiedź, jakie wpisy są potrzebne dla Pythona i VS Code (`__pycache__/`, `*.pyc`, `.venv/`, `.vscode/`, `.pytest_cache/`). Plik napisany samodzielnie. Sprawdzono, że `git status` nie pokazuje tych plików. |
| `kolekcja/__init__.py` | Claude | Doradztwo: wyjaśnienie, czym jest pakiet i po co jest ten plik, oraz podpowiedź struktury katalogów. Plik utworzony samodzielnie (pusty). |
| `requirements.txt` | Claude | Doradztwo: wyjaśnienie różnicy między samym `pytest` a pełnym `pip freeze`. Decyzję podjąłem i plik utworzyłem samodzielnie. Sprawdzono przez `pip install -r requirements.txt`. |
| `kolekcja/figurka.py`, klasa `Figurka` | Claude | Doradztwo: wyjaśnienie budowy klasy i konstruktora na abstrakcyjnym przykładzie z książką oraz uwagi do mojego kodu (nazwa klasy, konwencja `_`, wartości domyślne). Kod napisany samodzielnie. |
| `tests/test_figurka.py` | Claude | Doradztwo: wyjaśnienie budowy testu pytest na przykładzie z książką oraz uwaga o spójności nazw atrybutów. Test napisany samodzielnie. Sprawdzono przez `python -m pytest`. |
| `README.md`, ten rejestr | Claude | Doradztwo: wyjaśnienie formatu rejestru; treść tabeli przygotowana z pomocą Claude i sprawdzona przeze mnie. |
