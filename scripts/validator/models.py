"""Typed data models and schema parsing for Pterodactyl PTDL_v2 eggs."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

REQUIRED_EGG_FIELDS_V2: tuple[str, ...] = (
    "meta",
    "name",
    "author",
    "description",
    "features",
    "feature_limits",
    "file_denylist",
    "docker_images",
    "startup",
    "config",
    "scripts",
    "variables",
)

REQUIRED_CONFIG_FIELDS: tuple[str, ...] = ("startup", "logs", "stop")
REQUIRED_SCRIPTS_FIELDS: tuple[str, ...] = ("installation",)
REQUIRED_INSTALLATION_FIELDS: tuple[str, ...] = ("script", "container", "entrypoint")
REQUIRED_VARIABLE_FIELDS: tuple[str, ...] = (
    "name",
    "description",
    "env_variable",
    "user_viewable",
    "user_editable",
    "rules",
    "field_type",
)

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class EggMeta:
    """Metadata block for a PTDL_v2 egg."""

    version: str
    update_url: str | None = None


@dataclass(frozen=True)
class EggDocument:
    """Typed representation of a validated PTDL_v2 egg.json document."""

    name: str
    author: str
    description: str
    meta: EggMeta
    docker_images: dict[str, str]
    startup: str
    config: dict[str, Any]
    scripts: dict[str, Any]
    variables: list[dict[str, Any]]
    features: list[str]
    feature_limits: dict[str, Any]
    file_denylist: list[str]


@dataclass
class ValidationResult:
    """Outcome of a validation step."""

    ok: bool
    messages: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def _validate_meta(raw: dict[str, Any], errors: list[str]) -> EggMeta | None:
    meta = raw.get("meta")
    if meta is None:
        return None
    if not isinstance(meta, dict):
        errors.append("'meta' must be an object")
        return None
    version = meta.get("version")
    if version is None:
        errors.append("Missing required field: 'meta.version'")
        return None
    if version != "PTDL_v2":
        errors.append(f"meta.version must be 'PTDL_v2' (found: '{version}')")
        return None
    update_url = meta.get("update_url")
    return EggMeta(version=str(version), update_url=update_url if isinstance(update_url, str) else None)


def _validate_author(raw: dict[str, Any], errors: list[str]) -> str:
    author = raw.get("author", "")
    if not isinstance(author, str) or not author.strip():
        errors.append("'author' must be a non-empty string")
        return ""
    if not EMAIL_PATTERN.match(author.strip()):
        errors.append(f"'author' must be a valid email address (found: '{author}')")
    return author.strip()


def _validate_docker_images(raw: dict[str, Any], errors: list[str]) -> dict[str, str]:
    images = raw.get("docker_images")
    if images is None:
        return {}
    if not isinstance(images, dict) or len(images) == 0:
        errors.append("'docker_images' must be a non-empty object (PTDL_v2 format)")
        return {}
    valid_images: dict[str, str] = {}
    for key, value in images.items():
        if not isinstance(key, str) or not key.strip():
            errors.append(f"Invalid docker image key: '{key}'")
        if not isinstance(value, str) or not value.strip():
            errors.append(f"Invalid docker image value for '{key}': '{value}'")
        if isinstance(key, str) and isinstance(value, str) and key.strip() and value.strip():
            valid_images[key] = value
    return valid_images


def _validate_config(raw: dict[str, Any], errors: list[str]) -> None:
    if "config" not in raw:
        return
    config = raw["config"]
    if not isinstance(config, dict):
        errors.append("'config' must be an object")
        return
    if "files" not in config and "config_files" not in config:
        errors.append("Missing required config field: 'files' (or 'config_files')")
    for field_name in REQUIRED_CONFIG_FIELDS:
        if field_name not in config:
            errors.append(f"Missing required config field: '{field_name}'")


def _validate_scripts(raw: dict[str, Any], errors: list[str]) -> None:
    if "scripts" not in raw:
        return
    scripts = raw["scripts"]
    if not isinstance(scripts, dict):
        errors.append("'scripts' must be an object")
        return
    for field_name in REQUIRED_SCRIPTS_FIELDS:
        if field_name not in scripts:
            errors.append(f"Missing required script: '{field_name}'")
    if "installation" in scripts:
        install = scripts["installation"]
        if not isinstance(install, dict):
            errors.append("'scripts.installation' must be an object")
            return
        for field_name in REQUIRED_INSTALLATION_FIELDS:
            if field_name not in install:
                errors.append(f"Missing required installation field: '{field_name}'")


def _validate_variables(raw: dict[str, Any], errors: list[str]) -> None:
    if "variables" not in raw:
        return
    variables = raw["variables"]
    if not isinstance(variables, list):
        errors.append("'variables' must be an array")
        return
    for idx, var in enumerate(variables):
        if not isinstance(var, dict):
            errors.append(f"Variable at index {idx} must be an object")
            continue
        for field_name in REQUIRED_VARIABLE_FIELDS:
            if field_name not in var:
                label = var.get("env_variable", f"index {idx}")
                errors.append(f"Variable {label} missing required field: '{field_name}'")


def parse_egg_dict(raw: dict[str, Any]) -> tuple[EggDocument | None, list[str]]:
    """Validate and parse a raw JSON dictionary into a typed EggDocument."""
    errors: list[str] = []

    for field_name in REQUIRED_EGG_FIELDS_V2:
        if field_name not in raw:
            errors.append(f"Missing required field: '{field_name}'")

    meta = _validate_meta(raw, errors)
    author = _validate_author(raw, errors)
    docker_images = _validate_docker_images(raw, errors)

    startup = raw.get("startup", "")
    if "startup" in raw and (not isinstance(startup, str) or not startup.strip()):
        errors.append("'startup' must be a non-empty string")

    _validate_config(raw, errors)
    _validate_scripts(raw, errors)
    _validate_variables(raw, errors)

    if errors or meta is None:
        return None, errors

    doc = EggDocument(
        name=str(raw["name"]),
        author=author,
        description=str(raw["description"]),
        meta=meta,
        docker_images=docker_images,
        startup=str(startup),
        config=dict(raw["config"]),
        scripts=dict(raw["scripts"]),
        variables=list(raw["variables"]),
        features=list(raw["features"]),
        feature_limits=dict(raw["feature_limits"]),
        file_denylist=list(raw["file_denylist"]),
    )
    return doc, []
