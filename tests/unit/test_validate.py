"""Unit and repository validation tests for scripts/validator."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from validator.checks import (
    CREATOR_NAME,
    REPO_ROOT,
    check_duplicates,
    validate_all_eggs,
    validate_branding,
    validate_egg_json,
    validate_structure,
)
from validator.models import parse_egg_dict


def _sample_egg() -> dict[str, Any]:
    return {
        "meta": {"version": "PTDL_v2", "update_url": None},
        "name": "Databases - Sample",
        "author": "manish@arixbyte.com",
        "description": "Sample egg",
        "features": [],
        "file_denylist": [],
        "docker_images": {"Sample": "alpine:latest"},
        "startup": "echo ok",
        "config": {"files": "{}", "startup": "{}", "logs": "{}", "stop": "stop"},
        "scripts": {
            "installation": {
                "script": "#!/bin/sh\necho ok",
                "container": "ghcr.io/pterodactyl/installers:alpine",
                "entrypoint": "ash",
            }
        },
        "variables": [],
    }


def test_parse_valid_egg() -> None:
    doc, errors = parse_egg_dict(_sample_egg())
    assert errors == []
    assert doc is not None
    assert doc.author == "manish@arixbyte.com"
    assert doc.meta.version == "PTDL_v2"


def test_parse_rejects_non_email_author() -> None:
    raw = _sample_egg()
    raw["author"] = "manish@arixbyte.com (YADUVANSHI1816_)"
    doc, errors = parse_egg_dict(raw)
    assert doc is None
    assert any("valid email" in err for err in errors)


def test_parse_rejects_wrong_meta_version() -> None:
    raw = _sample_egg()
    raw["meta"] = {"version": "PTDL_v1"}
    doc, errors = parse_egg_dict(raw)
    assert doc is None
    assert any("PTDL_v2" in err for err in errors)


def test_parse_rejects_undefined_template_variable() -> None:
    raw = _sample_egg()
    raw["startup"] = "python3 {{MISSING_VAR}}"
    doc, errors = parse_egg_dict(raw)
    assert doc is None
    assert any("MISSING_VAR" in err for err in errors)


def test_parse_rejects_bash_apt_on_alpine() -> None:
    raw = _sample_egg()
    raw["scripts"]["installation"]["script"] = "#!/bin/bash\napt-get update"
    doc, errors = parse_egg_dict(raw)
    assert doc is None
    assert any("alpine" in err for err in errors)


def test_validate_egg_json_invalid_json(tmp_path: Path) -> None:
    egg_dir = tmp_path / "bad-egg"
    egg_dir.mkdir()
    (egg_dir / "egg.json").write_text("{not valid json", encoding="utf-8")

    ok, errors, data = validate_egg_json(egg_dir)
    assert not ok
    assert data == {}
    assert any("Invalid JSON" in err for err in errors)


def test_check_duplicates_detects_collision() -> None:
    eggs = {
        "categories/a/one": {"name": "Same Name"},
        "categories/b/two": {"name": "Same Name"},
    }
    ok, errors = check_duplicates(eggs)
    assert not ok
    assert len(errors) == 1
    assert "Same Name" in errors[0]


def test_validate_structure_missing_dirs(tmp_path: Path) -> None:
    result = validate_structure(tmp_path)
    assert not result.ok
    assert any("Missing required directory" in msg for msg in result.messages)


def test_validate_branding_checks_creator(tmp_path: Path) -> None:
    egg_dir = tmp_path / "categories" / "databases" / "demo"
    egg_dir.mkdir(parents=True)
    (egg_dir / "egg.json").write_text(json.dumps(_sample_egg()), encoding="utf-8")
    (egg_dir / "README.md").write_text("# Demo\nNo attribution", encoding="utf-8")
    (tmp_path / "README.md").write_text(f"# Root\n{CREATOR_NAME}", encoding="utf-8")

    ok, errors = validate_branding(tmp_path)
    assert not ok
    assert any("Missing mandatory creator attribution" in err for err in errors)


def test_repository_eggs_and_structure_pass() -> None:
    assert validate_structure(REPO_ROOT).ok
    ok, errors, egg_data = validate_all_eggs(REPO_ROOT)
    assert ok, errors
    assert len(egg_data) == 66
    dup_ok, dup_errors = check_duplicates(egg_data)
    assert dup_ok, dup_errors
    brand_ok, brand_errors = validate_branding(REPO_ROOT)
    assert brand_ok, brand_errors
