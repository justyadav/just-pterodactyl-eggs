"""Validation checks for repository structure, eggs, duplicates, Docker images, and branding."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import requests

from validator.models import ValidationResult, parse_egg_dict

logger = logging.getLogger(__name__)

REPO_ROOT: Path = Path(__file__).resolve().parent.parent.parent
CATEGORIES_DIR: Path = REPO_ROOT / "categories"

CREATOR_NAME = "YADUVANSHI1816_"
CREATOR_URL = "https://github.com/YADUVANSHI1816_"

EXPECTED_CATEGORIES: tuple[str, ...] = (
    "languages",
    "discord-bots",
    "telegram-bots",
    "databases",
    "web-hosting",
    "game-servers",
    "utility-monitoring",
)


def validate_structure(repo_root: Path = REPO_ROOT) -> ValidationResult:
    """Validate repository directory and required root files."""
    errors: list[str] = []

    required_dirs = (
        repo_root / "categories",
        repo_root / "docs",
        repo_root / "scripts",
        repo_root / ".github",
        repo_root / ".github" / "ISSUE_TEMPLATE",
        repo_root / ".github" / "workflows",
    )
    for dir_path in required_dirs:
        if not dir_path.exists():
            errors.append(f"Missing required directory: {dir_path.relative_to(repo_root)}")
        elif not dir_path.is_dir():
            errors.append(
                f"Path exists but is not a directory: {dir_path.relative_to(repo_root)}"
            )

    required_files = (
        repo_root / "README.md",
        repo_root / "LICENSE",
        repo_root / "CONTRIBUTING.md",
        repo_root / "SECURITY.md",
        repo_root / "CHANGELOG.md",
        repo_root / ".gitignore",
    )
    for file_path in required_files:
        if not file_path.exists():
            errors.append(f"Missing required file: {file_path.relative_to(repo_root)}")

    for cat in EXPECTED_CATEGORIES:
        if not (repo_root / "categories" / cat).exists():
            errors.append(f"Missing category directory: categories/{cat}")

    if errors:
        return ValidationResult(ok=False, messages=errors)
    return ValidationResult(ok=True, messages=["Repository structure is valid"])


def resolve_egg_json(egg_dir: Path) -> Path | None:
    """Return the egg JSON path inside an egg directory (<name>.json or legacy egg.json)."""
    named = egg_dir / f"{egg_dir.name}.json"
    if named.is_file():
        return named
    legacy = egg_dir / "egg.json"
    if legacy.is_file():
        return legacy
    return None


def find_all_eggs(categories_dir: Path | None = None) -> list[Path]:
    """Find all egg directories containing a valid egg JSON under categories/."""
    target_dir = categories_dir if categories_dir is not None else CATEGORIES_DIR
    if not target_dir.exists():
        return []

    eggs: list[Path] = []
    for category_dir in target_dir.iterdir():
        if not category_dir.is_dir():
            continue
        for egg_dir in category_dir.iterdir():
            if egg_dir.is_dir() and resolve_egg_json(egg_dir) is not None:
                eggs.append(egg_dir)
    return sorted(eggs)


def validate_egg_json(egg_path: Path) -> tuple[bool, list[str], dict[str, Any]]:
    """Validate a single egg JSON file in PTDL_v2 format."""
    egg_json_path = resolve_egg_json(egg_path)
    if egg_json_path is None:
        return False, [f"Missing egg JSON file in: {egg_path}"], {}
    try:
        raw_text = egg_json_path.read_text(encoding="utf-8")
        egg_data: Any = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return False, [f"Invalid JSON: {exc}"], {}
    except OSError as exc:
        return False, [f"Failed to read {egg_json_path.name}: {exc}"], {}

    if not isinstance(egg_data, dict):
        return False, ["egg.json root must be a JSON object"], {}

    _, errors = parse_egg_dict(egg_data)
    return len(errors) == 0, errors, egg_data


def validate_all_eggs(
    repo_root: Path = REPO_ROOT,
) -> tuple[bool, list[str], dict[str, dict[str, Any]]]:
    """Validate all egg.json files in the repository."""
    eggs = find_all_eggs(repo_root / "categories")
    if not eggs:
        return False, ["No eggs found in repository"], {}

    logger.info("Found %d egg(s) to validate", len(eggs))
    all_errors: list[str] = []
    all_egg_data: dict[str, dict[str, Any]] = {}

    for egg_path in eggs:
        rel_path = egg_path.relative_to(repo_root)
        valid, errors, egg_data = validate_egg_json(egg_path)
        if not valid:
            for err in errors:
                all_errors.append(f"[{rel_path}] {err}")
        else:
            logger.debug("Validated %s - OK", rel_path)
        all_egg_data[str(rel_path)] = egg_data

    return len(all_errors) == 0, all_errors, all_egg_data


def check_duplicates(egg_data: dict[str, dict[str, Any]]) -> tuple[bool, list[str]]:
    """Check for duplicate egg names across all discovered eggs."""
    seen_names: dict[str, list[str]] = {}
    for path, data in egg_data.items():
        name = data.get("name", "")
        if isinstance(name, str) and name:
            seen_names.setdefault(name, []).append(path)

    errors = [
        f"Duplicate egg name '{name}' found in: {', '.join(paths)}"
        for name, paths in seen_names.items()
        if len(paths) > 1
    ]
    return len(errors) == 0, errors


def _check_ghcr_image(repo: str, tag: str, image: str) -> tuple[bool, str]:
    """Check if a Docker image tag exists on GitHub Container Registry (ghcr.io)."""
    token_url = f"https://ghcr.io/token?service=ghcr.io&scope=repository:{repo}:pull"
    headers = {
        "Accept": (
            "application/vnd.oci.image.index.v1+json, "
            "application/vnd.docker.distribution.manifest.list.v2+json, "
            "application/vnd.oci.image.manifest.v1+json, "
            "application/vnd.docker.distribution.manifest.v2+json"
        )
    }
    try:
        token_resp = requests.get(token_url, timeout=10)
        if token_resp.status_code == 200:
            token = token_resp.json().get("token")
            if token:
                headers["Authorization"] = f"Bearer {token}"
        manifest_url = f"https://ghcr.io/v2/{repo}/manifests/{tag}"
        response = requests.head(manifest_url, headers=headers, timeout=10)
        if response.status_code == 405:
            response = requests.get(manifest_url, headers=headers, timeout=10)
    except requests.Timeout:
        return False, f"Timeout checking {image}"
    except requests.RequestException as exc:
        return False, f"Network error checking {image}: {exc}"

    if response.status_code == 200:
        return True, f"Image {image} exists"
    if response.status_code in (401, 403, 404):
        return False, f"Image {image} not found or private (HTTP {response.status_code})"
    return False, f"Error checking {image}: HTTP {response.status_code}"


def check_docker_image_exists(image: str) -> tuple[bool, str]:
    """Check if a Docker image tag exists on Docker Hub or GHCR."""
    if ":" in image and not image.startswith(("http://", "https://")):
        repo, tag = image.rsplit(":", 1)
    else:
        repo, tag = image, "latest"

    if repo.startswith("ghcr.io/"):
        return _check_ghcr_image(repo.removeprefix("ghcr.io/"), tag, image)

    if "/" not in repo:
        repo = f"library/{repo}"

    url = f"https://hub.docker.com/v2/repositories/{repo}/tags/{tag}/"
    try:
        response = requests.get(url, timeout=10)
    except requests.Timeout:
        return False, f"Timeout checking {image}"
    except requests.RequestException as exc:
        return False, f"Network error checking {image}: {exc}"

    if response.status_code == 200:
        return True, f"Image {image} exists"
    if response.status_code == 404:
        return False, f"Image {image} not found (404)"
    return False, f"Error checking {image}: HTTP {response.status_code}"


def validate_docker_images(repo_root: Path = REPO_ROOT) -> tuple[bool, list[str]]:
    """Validate all Docker images referenced in eggs."""
    eggs = find_all_eggs(repo_root / "categories")
    logger.info("Checking Docker images for %d egg(s)...", len(eggs))

    errors: list[str] = []
    checked_images: set[str] = set()
    report: dict[str, list[dict[str, Any]]] = {
        "checked": [],
        "passed": [],
        "failed": [],
        "warnings": [],
    }

    for egg_path in eggs:
        rel_path = str(egg_path.relative_to(repo_root))
        valid, _, egg_data = validate_egg_json(egg_path)
        if not valid:
            continue

        images = egg_data.get("docker_images", {})
        image_list = list(images.values()) if isinstance(images, dict) else []

        for image in image_list:
            if not isinstance(image, str) or image in checked_images:
                continue
            checked_images.add(image)

            if image.startswith(("local/", "build/")):
                logger.warning("[%s] Local image (not checked): %s", rel_path, image)
                report["warnings"].append({"egg": rel_path, "image": image, "reason": "local"})
                continue

            exists, msg = check_docker_image_exists(image)
            if exists:
                logger.info("  [OK] %s", image)
                report["passed"].append({"egg": rel_path, "image": image})
            else:
                logger.error("  [FAIL] %s - %s", image, msg)
                errors.append(f"[{rel_path}] Docker image not found: {image} ({msg})")
                report["failed"].append({"egg": rel_path, "image": image, "error": msg})

            report["checked"].append({"egg": rel_path, "image": image, "exists": exists})

    report_path = repo_root / "docker-validation-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    logger.info("Docker validation report saved to: %s", report_path)
    return len(errors) == 0, errors


def validate_branding(repo_root: Path = REPO_ROOT) -> tuple[bool, list[str]]:
    """Check that all eggs and root README include original creator attribution."""
    errors: list[str] = []
    eggs = find_all_eggs(repo_root / "categories")
    logger.info("Checking branding for %d egg(s)...", len(eggs))

    for egg_path in eggs:
        rel_path = egg_path.relative_to(repo_root)
        readme_path = egg_path / "README.md"
        if not readme_path.exists():
            errors.append(f"[{rel_path}] Missing README.md")
            continue

        try:
            content = readme_path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"[{rel_path}] Failed to read README.md: {exc}")
            continue

        if CREATOR_NAME not in content:
            errors.append(f"[{rel_path}] Missing mandatory creator attribution: '{CREATOR_NAME}'")

    main_readme = repo_root / "README.md"
    if not main_readme.exists():
        errors.append("[Root README] Missing README.md")
    else:
        try:
            if CREATOR_NAME not in main_readme.read_text(encoding="utf-8"):
                errors.append("[Root README] Missing creator attribution")
        except OSError as exc:
            errors.append(f"[Root README] Failed to read README.md: {exc}")

    return len(errors) == 0, errors


def validate_single_egg(egg_path: Path) -> tuple[bool, list[str]]:
    """Validate a single egg directory."""
    if not egg_path.exists():
        return False, [f"Egg path does not exist: {egg_path}"]
    if not egg_path.is_dir():
        return False, [f"Egg path is not a directory: {egg_path}"]
    if resolve_egg_json(egg_path) is None:
        return False, [f"Missing egg JSON in: {egg_path}"]

    _, errors, _ = validate_egg_json(egg_path)

    readme = egg_path / "README.md"
    if not readme.exists():
        errors.append("Missing README.md")
    else:
        try:
            if CREATOR_NAME not in readme.read_text(encoding="utf-8"):
                errors.append(f"README.md missing creator attribution: '{CREATOR_NAME}'")
        except OSError as exc:
            errors.append(f"Failed to read README.md: {exc}")

    if not (egg_path / "CHANGELOG.md").exists():
        errors.append("Missing CHANGELOG.md (recommended)")

    return len(errors) == 0, errors
