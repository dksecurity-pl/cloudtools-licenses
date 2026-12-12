# cloudtools-module-template

Działający moduł przykładowy CloudTools (`example`) i szablon kolejnych modułów. Pokazuje każdy element kontraktu v1:
polecenia CLI, ekrany GUI w design systemie Grafit, teksty PL/EN w plikach, konfigurację z migracją, diagnostykę,
blokadę bez licencji i import starej konfiguracji. Pełny przewodnik: `cloudtools-core/docs/module-guide.md`.

## Nowy moduł w 10 krokach

1. Skopiuj ten katalog jako nowe repozytorium (np. `cost-analyzer`).
2. Zmień nazwy: paczka w `pyproject.toml` (`name`), katalog `src/cloudtools_example` → `src/<twoja_paczka>`,
   entry point `[project.entry-points."cloudtools.modules"]` (nazwa = id modułu, kebab-case), `MODULE_ID`,
   `package=` w `cloudtools_module.py` i przestrzeń nazw w `cli.py`.
3. Uzupełnij `ui/messages.pl.yaml` i `ui/messages.en.yaml` (zawsze oba, te same klucze): `module.name`,
   `module.description`, menu, przyciski, komunikaty, pomoc CLI.
4. Ustaw `ui/ui.yaml`: menu (strony GUI), linki, wartości domyślne, `unlicensed` (co działa bez licencji),
   `overridable` (co organizacja może zmienić).
5. Zdefiniuj model `Settings` (plik `modules/<id>.json`), `schema_version` i `migrate()` przy każdej zmianie formatu.
6. Polecenia: grupa click w `cli.py`; kontekst przez `current_context()`; każde polecenie z wynikiem ma `--json`.
7. Ekrany: `ui/static/index.html` z `/core/grafit.css` i `/core/grafit.js`; teksty przez `data-i18n` / `Grafit.t`;
   API przez `Grafit.api("/…")` → trasy z `routes()`.
8. Licencja: `license_context()` zwraca faktyczny tenant (claim `tid` z tokenu) i organizację GCP (z API);
   menedżer sprawdza licencję przed każdym poleceniem i trasą; nie pisz własnego kodu licencji.
9. Testy: `tests/test_contract.py` (kontrakt, teksty, migracja) zostaje bez zmian poza nazwami.
10. Wydanie: wpis w CHANGELOG, podniesienie `__version__`, tag `vX.Y.Z`; wspólny workflow buildu i
    `ct-owner release publish` (cloudtools-internal). Nowe `id` trzeba dodać do licencji klientów (`ct-owner license`).

## Praca deweloperska

```bash
uv venv && uv pip install -e ../cloudtools-core -e ../cloudtools -e ".[dev]"
uv run pytest
uv run cloudtools example status        # moduł widziany przez menedżera
uv run cloudtools gui                   # ekrany modułu w GUI
```
