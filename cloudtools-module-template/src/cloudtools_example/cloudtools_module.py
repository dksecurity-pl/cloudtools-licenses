"""Rejestracja modułu w CloudTools (kontrakt v1). Jedyny plik, który menedżer czyta przez entry point.

Wszystko, co widzi użytkownik (nazwa, opis, menu, przyciski, komunikaty), jest w `ui/messages.*.yaml`, a parametry
interfejsu (menu, linki, domyślne wartości, co działa bez licencji) w `ui/ui.yaml`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from cloudtools_core.licensing import LicenseContext
from cloudtools_core.module_api import CheckResult, LegacyImport, ModuleContext, ModuleSpec, Route, RouteRequest
from pydantic import BaseModel, ConfigDict, Field

from . import __version__, build_info

MODULE_ID = "example"


class Settings(BaseModel):
    """Plik `modules/example.json` w repozytorium konfiguracji centralnej (schema_version 2)."""

    model_config = ConfigDict(extra="ignore")
    greeting: str = Field("Hello", description="Powitanie używane przez `hello`")
    repositories: list[str] = Field(default_factory=list, description="Repozytoria, które moduł obsługuje")


def migrate(data: dict[str, Any], from_version: int) -> tuple[dict[str, Any], list[str]]:
    """Migracja starszego pliku: wersja 1 miała klucz `welcome` zamiast `greeting`."""
    notes: list[str] = []
    if from_version < 2 and "welcome" in data:
        data["greeting"] = data.pop("welcome")
        notes.append("welcome → greeting")
    return data, notes


def license_context(ctx: ModuleContext) -> LicenseContext:
    """Prawdziwy moduł bierze tenant z tokenu (claim `tid`) i organizację z API GCP. Przykład: z wybranego środowiska."""
    env = ctx.environment
    return LicenseContext(env.tenant_id if env else None, env.gcp_org_id if env else None)


def doctor(ctx: ModuleContext) -> list[CheckResult]:
    settings: Settings = ctx.settings  # type: ignore[assignment]
    return [
        CheckResult("doctor.settings", True),
        CheckResult("doctor.repositories", bool(settings.repositories), {"count": len(settings.repositories)}),
    ]


def import_legacy(path: Path) -> LegacyImport:
    """Przeniesienie starego pliku YAML: `language` i `tenant_id` do cloudtools.json, reszta do modules/example.json."""
    old = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    shared: dict[str, Any] = {}
    if old.get("language"):
        shared["language"] = old.pop("language")
    if old.get("tenant_id"):
        shared["environments"] = {"default": {"tenant_id": old.pop("tenant_id")}}
        shared["default_environment"] = "default"
    return LegacyImport(shared, old, [])


# --------------------------------------------------------------------------- API ekranów modułu

def _status(req: RouteRequest) -> dict[str, Any]:
    return {"module": MODULE_ID, "version": __version__, "environment": req.ctx.environment_name}


def _hello(req: RouteRequest) -> dict[str, Any]:
    settings: Settings = req.ctx.settings  # type: ignore[assignment]
    name = req.query.get("name") or req.ctx.ui.default("name", "CloudTools")
    return {"text": req.ctx.tr("hello.result", greeting=settings.greeting, name=name)}


def _repositories(req: RouteRequest) -> Any:
    settings: Settings = req.ctx.settings  # type: ignore[assignment]
    if req.method == "POST":
        repo = str((req.body or {}).get("name") or "").strip()
        if not repo:
            return 400, {"error": req.ctx.tr("repos.error_empty")}
        return {"added": repo, "note": req.ctx.tr("repos.added_note")}
    return {"repositories": settings.repositories}


def routes() -> list[Route]:
    return [
        Route("GET", "/status", _status),
        Route("GET", "/hello", _hello),
        Route("GET", "/repositories", _repositories),
        Route("POST", "/repositories", _repositories),
    ]


def _cli():
    from .cli import group

    return group


spec = ModuleSpec(
    id=MODULE_ID,
    version=__version__,
    package="cloudtools_example",
    requires_core=">=1.0,<2",
    requires_modules={},                 # np. {"project-vending": ">=0.70"}
    cli=_cli,
    routes=routes,
    config_model=Settings,
    schema_version=2,
    migrate=migrate,
    doctor=doctor,
    license_context=license_context,
    import_legacy=import_legacy,
    release=build_info.RELEASE,
    core_key_fingerprint=build_info.CORE_KEY_FINGERPRINT,
)
