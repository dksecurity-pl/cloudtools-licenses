"""Minimalny zestaw testów każdego modułu CloudTools (lista kontrolna, punkt 11)."""

import json

from cloudtools_core import config, i18n
from cloudtools_core.testing import assert_i18n_complete, assert_module_contract

from cloudtools_example.cloudtools_module import Settings, import_legacy, migrate, spec


def test_contract():
    assert_module_contract(spec)


def test_texts_complete_in_both_languages():
    assert_i18n_complete("cloudtools_example", ("module.name", "module.description"))


def test_migration_from_schema_1(tmp_path):
    root = tmp_path / "repo"
    (root / "modules").mkdir(parents=True)
    (root / "modules" / "example.json").write_text(json.dumps({"schema_version": 1, "welcome": "Cześć"}))
    loaded = config.load(config.ConfigSource(root, "explicit"), tmp_path / "none.json")
    result = config.module_config(loaded, "example", Settings, spec.schema_version, migrate)
    assert result.migrated and result.value.greeting == "Cześć"


def test_import_legacy(tmp_path):
    old = tmp_path / "old.yaml"
    old.write_text("language: en\ntenant_id: T1\ngreeting: Hi\n")
    result = import_legacy(old)
    assert result.shared["environments"]["default"]["tenant_id"] == "T1"
    assert result.module == {"greeting": "Hi"}


def test_cli_help_texts_exist():
    msgs = i18n.Messages()
    msgs.add_package("example", "cloudtools_example")
    for key in ("cli.help", "cli.status.help", "cli.hello.help"):
        assert msgs.has(f"example.{key}", "pl") and msgs.has(f"example.{key}", "en")
