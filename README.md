# CloudTools

Jedna aplikacja do zarządzania modułami chmurowymi dksecurity: menedżer z lokalnym GUI, licencja per klient
(wiele tenantów, organizacji GCP i modułów), instalacja i aktualizacja każdej części osobno.

| Repozytorium | Widoczność | Rola |
| --- | --- | --- |
| `cloudtools-core/` | prywatne | biblioteka wspólna: kontrakt modułu v1, licencje v2, katalog wydań, konfiguracja JSON, teksty PL/EN, design system „Grafit” |
| `cloudtools/` | prywatne | menedżer `cloudtools` (CLI i GUI): instalacja, aktualizacje, licencja, konfiguracja centralna; ADR-y, prompty, skrypty instalacyjne |
| `cloudtools-module-template/` | prywatne | działający moduł przykładowy `example` — wzór każdego modułu |
| `cloudtools-internal/` | prywatne, tylko właściciel | `ct-owner`: klucze, licencje klientów, cofanie, build skompilowanych wydań, publikacja |
| `cloudtools-releases/` | **publiczne** | strona instalacji, podpisany katalog, indeks paczek (GitHub Pages) |
| `cloudtools-licenses/` | **publiczne** | podpisana lista cofniętych licencji (GitHub Pages) |

**Instalacja** (deweloperska, u klienta, wydawanie wersji): [cloudtools/docs/installation.md](cloudtools/docs/installation.md).
**Właściciel** (klucze, wydania, licencje): [cloudtools-internal/docs/owner-guide.md](cloudtools-internal/docs/owner-guide.md).
**Moduły**: [cloudtools-core/docs/module-guide.md](cloudtools-core/docs/module-guide.md), prompty: `cloudtools/docs/prompts/`.

Szybki start (deweloperski):

```bash
uv venv --python 3.12
uv pip install -e cloudtools-core -e "cloudtools[dev]" -e cloudtools-module-template -e "cloudtools-internal[dev]"
.venv/bin/cloudtools gui
```
