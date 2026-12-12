"""Polecenia modułu. U klienta: `cloudtools example …` (menedżer sprawdza licencję i podaje kontekst).

Pomoc poleceń też pochodzi z `ui/messages.*.yaml`: funkcja `_h` czyta tekst w języku z CLOUDTOOLS_LANG albo systemu.
Każde polecenie z wynikiem ma `--json` (automatyzacja i pipeline'y).
"""

from __future__ import annotations

import json

import click
from cloudtools_core import i18n
from cloudtools_core.module_api import current_context

_MSG = i18n.Messages()
_MSG.add_package("example", "cloudtools_example")
_LANG = i18n.resolve_language()


def _h(key: str) -> str:
    return _MSG.t(f"example.cli.{key}", _LANG)


@click.group(help=_h("help"))
def group() -> None:
    pass


@group.command(help=_h("status.help"))
@click.option("--json", "as_json", is_flag=True, help=_h("json"))
def status(as_json: bool) -> None:
    ctx = current_context()
    data = {"module": ctx.spec.id, "version": ctx.spec.version, "environment": ctx.environment_name or "—"}
    click.echo(json.dumps(data) if as_json else ctx.tr("status.text", **data))


@group.command(help=_h("hello.help"))
@click.option("--name", default=None, help=_h("hello.name"))
@click.option("--json", "as_json", is_flag=True, help=_h("json"))
def hello(name: str | None, as_json: bool) -> None:
    ctx = current_context()
    text = ctx.tr("hello.result", greeting=ctx.settings.greeting, name=name or ctx.ui.default("name", "CloudTools"))
    click.echo(json.dumps({"text": text}) if as_json else text)


def main() -> None:
    """Własne polecenie modułu (praca deweloperska) — uruchamia go przez menedżera, żeby był kontekst."""
    import sys

    from cloudtools.cli import build_cli  # menedżer w tym samym środowisku deweloperskim

    build_cli()(["example", *sys.argv[1:]], prog_name="cloudtools")
