#!/usr/bin/env python3
"""
Just Pterodactyl Eggs - Validation Script

This script validates:
1. Repository structure
2. Egg JSON schema compliance (PTDL_v2 format)
3. Required fields in egg.json
4. Docker image availability
4. Duplicate egg identifiers
5. Branding compliance in README files

Usage:
    python scripts/validate.py                    # Run all validations
    python scripts/validate.py --structure        # Validate repository structure only
    python scripts/validate.py --eggs             # Validate all egg.json files
    python scripts/validate.py --docker           # Check Docker image availability
    python scripts/validate.py --duplicates       # Check for duplicate egg IDs
    python scripts/validate.py --branding         # Check branding compliance
    python scripts/validate.py --egg PATH         # Validate specific egg
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any, Optional
import requests
import subprocess

# =============================================================================
# Configuration
# =============================================================================

REPO_ROOT = Path(__file__).parent.parent
CATEGORIES_DIR = REPO_ROOT / "categories"
DOCS_DIR = REPO_ROOT / "docs"
SCRIPTS_DIR = REPO_ROOT / "scripts"

# PTDL_v2 required fields
REQUIRED_EGG_FIELDS_V2 = [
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
    "variables"
]

REQUIRED_META_FIELDS = ["version"]
# PTDL_v2 uses 'files' key in config (official format), but some eggs may use 'config_files'
# We accept either for validation
REQUIRED_CONFIG_FIELDS = ["startup", "logs", "stop"]
REQUIRED_SCRIPTS_FIELDS = ["installation"]
REQUIRED_INSTALLATION_FIELDS = ["script", "container", "entrypoint"]
REQUIRED_VARIABLE_FIELDS = ["name", "description", "env_variable", "user_viewable", "user_editable", "rules", "field_type"]

CREATOR_NAME = "YADUVANSHI1816_"
CREATOR_URL = "https://github.com/YADUVANSHI1816_"

# =============================================================================
# Utility Functions
# =============================================================================

def print_header(text: str):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_success(text: str):
    print(f"  [OK] {text}")

def print_error(text: str):
    print(f"  [ERROR] {text}")

def print_warning(text: str):
    print(f"  [WARN] {text}")

def print_info(text: str):
    print(f"  [INFO] {text}")

# =============================================================================
# Structure Validation
# =============================================================================

def validate_structure() -> Tuple[bool, List[str]]:
    """Validate repository directory structure."""
    errors = []

    required_dirs = [
        CATEGORIES_DIR,
        DOCS_DIR,
        SCRIPTS_DIR,
        REPO_ROOT / ".github",
        REPO_ROOT / ".github" / "ISSUE_TEMPLATE",
        REPO_ROOT / ".github" / "workflows",
    ]

    for dir_path in required_dirs:
        if not dir_path.exists():
            errors.append(f"Missing required directory: {dir_path.relative_to(REPO_ROOT)}")
        elif not dir_path.is_dir():
            errors.append(f"Path exists but is not a directory: {dir_path.relative_to(REPO_ROOT)}")

    required_files = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "LICENSE",
        REPO_ROOT / "CONTRIBUTING.md",
        REPO_ROOT / "SECURITY.md",
        REPO_ROOT / "CHANGELOG.md",
        REPO_ROOT / ".gitignore",
    ]

    for file_path in required_files:
        if not file_path.exists():
            errors.append(f"Missing required file: {file_path.relative_to(REPO_ROOT)}")

    # Check categories subdirectories
    expected_categories = [
        "languages", "discord-bots", "telegram-bots", "databases",
        "web-hosting", "game-servers", "utility-monitoring"
    ]

    for cat in expected_categories:
        cat_dir = CATEGORIES_DIR / cat
        if not cat_dir.exists():
            errors.append(f"Missing category directory: categories/{cat}")

    if errors:
        return False, errors

    return True, ["Repository structure is valid"]

# =============================================================================
# Egg Discovery
# =============================================================================

def find_all_eggs() -> List[Path]:
    """Find all egg directories in the repository."""
    eggs = []
    if not CATEGORIES_DIR.exists():
        return eggs

    for category_dir in CATEGORIES_DIR.iterdir():
        if not category_dir.is_dir():
            continue
        for egg_dir in category_dir.iterdir():
            if egg_dir.is_dir() and (egg_dir / "egg.json").exists():
                eggs.append(egg_dir)
    return sorted(eggs)

# =============================================================================
# Egg JSON Validation (PTDL_v2 Format)
# =============================================================================

def validate_egg_json(egg_path: Path) -> Tuple[bool, List[str], Dict[str, Any]]:
    """Validate a single egg.json file in PTDL_v2 format."""
    errors = []
    egg_json_path = egg_path / "egg.json"

    try:
        with open(egg_json_path, 'r', encoding='utf-8') as f:
            egg_data = json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"Invalid JSON: {e}")
        return False, errors, {}
    except Exception as e:
        errors.append(f"Failed to read egg.json: {e}")
        return False, errors, {}

    # Check meta.version (PTDL_v2 requirement)
    if "meta" not in egg_data:
        errors.append("Missing required field: 'meta'")
    else:
        meta = egg_data["meta"]
        if not isinstance(meta, dict):
            errors.append("'meta' must be an object")
        elif "version" not in meta:
            errors.append("Missing required field: 'meta.version'")
        elif meta["version"] != "PTDL_v2":
            errors.append(f"meta.version must be 'PTDL_v2' (found: '{meta['version']}')")

    # Check required fields
    for field in REQUIRED_EGG_FIELDS_V2:
        if field not in egg_data:
            errors.append(f"Missing required field: '{field}'")

    # Validate author contains creator name
    if "author" in egg_data:
        author = egg_data["author"]
        if CREATOR_NAME not in author:
            errors.append(f"Author must include '{CREATOR_NAME}' (current: '{author}')")

    # Validate docker_images is a non-empty object (PTDL_v2 format)
    if "docker_images" in egg_data:
        images = egg_data["docker_images"]
        if not isinstance(images, dict) or len(images) == 0:
            errors.append("'docker_images' must be a non-empty object (PTDL_v2 format)")
        else:
            for key, value in images.items():
                if not isinstance(key, str) or not key.strip():
                    errors.append(f"Invalid docker image key: '{key}'")
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"Invalid docker image value for '{key}': '{value}'")

    # Validate startup command
    if "startup" in egg_data:
        startup = egg_data["startup"]
        if not isinstance(startup, str) or not startup.strip():
            errors.append("'startup' must be a non-empty string")

    # Validate config object
    if "config" in egg_data:
        config = egg_data["config"]
        if not isinstance(config, dict):
            errors.append("'config' must be an object")
        else:
            # Check for either 'files' (official PTDL_v2) or 'config_files' (legacy)
            has_files = "files" in config or "config_files" in config
            if not has_files:
                errors.append("Missing required config field: 'files' (or 'config_files')")
            
            for field in REQUIRED_CONFIG_FIELDS:
                if field not in config:
                    errors.append(f"Missing required config field: '{field}'")

    # Validate scripts
    if "scripts" in egg_data:
        scripts = egg_data["scripts"]
        if not isinstance(scripts, dict):
            errors.append("'scripts' must be an object")
        else:
            for field in REQUIRED_SCRIPTS_FIELDS:
                if field not in scripts:
                    errors.append(f"Missing required script: '{field}'")
            
            # Validate installation script
            if "installation" in scripts:
                install = scripts["installation"]
                if not isinstance(install, dict):
                    errors.append("'scripts.installation' must be an object")
                else:
                    for field in REQUIRED_INSTALLATION_FIELDS:
                        if field not in install:
                            errors.append(f"Missing required installation field: '{field}'")

    # Validate variables array
    if "variables" in egg_data:
        variables = egg_data["variables"]
        if not isinstance(variables, list):
            errors.append("'variables' must be an array")
        else:
            for i, var in enumerate(variables):
                if not isinstance(var, dict):
                    errors.append(f"Variable at index {i} must be an object")
                else:
                    for field in REQUIRED_VARIABLE_FIELDS:
                        if field not in var:
                            errors.append(f"Variable {var.get('env_variable', f'index {i}')} missing required field: '{field}'")

    return len(errors) == 0, errors, egg_data

def validate_all_eggs() -> Tuple[bool, List[str], Dict[str, Dict]]:
    """Validate all egg.json files in the repository."""
    all_errors = []
    all_egg_data = {}
    eggs = find_all_eggs()

    if not eggs:
        return False, ["No eggs found in repository"], {}

    print_info(f"Found {len(eggs)} egg(s) to validate")

    for egg_path in eggs:
        rel_path = egg_path.relative_to(REPO_ROOT)
        print_info(f"Validating: {rel_path}")
        valid, errors, egg_data = validate_egg_json(egg_path)

        if not valid:
            for err in errors:
                all_errors.append(f"[{rel_path}] {err}")
        else:
            print_success(f"  {rel_path} - OK")

        # Store egg data for duplicate checking
        egg_id = egg_data.get("name", str(rel_path))
        all_egg_data[str(rel_path)] = egg_data

    return len(all_errors) == 0, all_errors, all_egg_data

# =============================================================================
# Duplicate ID Check
# =============================================================================

def check_duplicates(egg_data: Dict[str, Dict]) -> Tuple[bool, List[str]]:
    """Check for duplicate egg identifiers."""
    errors = []
    seen_names: Dict[str, List[str]] = {}

    for path, data in egg_data.items():
        # Check name field
        name = data.get("name", "")
        if name:
            if name not in seen_names:
                seen_names[name] = []
            seen_names[name].append(path)

    for name, paths in seen_names.items():
        if len(paths) > 1:
            errors.append(f"Duplicate egg name '{name}' found in: {', '.join(paths)}")

    return len(errors) == 0, errors

# =============================================================================
# Docker Image Validation
# =============================================================================

def check_docker_image_exists(image: str) -> Tuple[bool, str]:
    """Check if a Docker image exists on Docker Hub."""
    try:
        # Parse image name and tag
        if ":" in image and not image.startswith("http://") and not image.startswith("https://"):
            repo, tag = image.rsplit(":", 1)
        else:
            repo = image
            tag = "latest"

        # Official images (no slash) live under the 'library' namespace on Docker Hub
        if "/" not in repo:
            repo = f"library/{repo}"

        # Use Docker Hub API v2
        url = f"https://hub.docker.com/v2/repositories/{repo}/tags/{tag}/"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return True, f"Image {image} exists"
        elif response.status_code == 404:
            return False, f"Image {image} not found (404)"
        else:
            return False, f"Error checking {image}: HTTP {response.status_code}"
    except requests.Timeout:
        return False, f"Timeout checking {image}"
    except Exception as e:
        return False, f"Error checking {image}: {str(e)}"

def validate_docker_images() -> Tuple[bool, List[str]]:
    """Validate all Docker images referenced in eggs."""
    errors = []
    warnings = []
    eggs = find_all_eggs()

    print_info(f"Checking Docker images for {len(eggs)} egg(s)...")

    checked_images: Set[str] = set()
    report = {
        "checked": [],
        "passed": [],
        "failed": [],
        "warnings": []
    }

    for egg_path in eggs:
        rel_path = egg_path.relative_to(REPO_ROOT)
        valid, _, egg_data = validate_egg_json(egg_path)

        if not valid:
            continue

        # PTDL_v2 format: docker_images is an object
        images = egg_data.get("docker_images", {})
        if isinstance(images, dict):
            image_list = list(images.values())
        elif isinstance(images, list):
            image_list = images
        else:
            image_list = []

        for image in image_list:
            if image in checked_images:
                continue
            checked_images.add(image)

            # Skip local/build images
            if image.startswith("local/") or image.startswith("build/"):
                warnings.append(f"[{rel_path}] Local image (not checked): {image}")
                report["warnings"].append({"egg": str(rel_path), "image": image, "reason": "local"})
                continue

            print_info(f"  Checking: {image}")
            exists, msg = check_docker_image_exists(image)

            if exists:
                print_success(f"  [OK] {image}")
                report["passed"].append({"egg": str(rel_path), "image": image})
            else:
                print_error(f"  [FAIL] {image} - {msg}")
                errors.append(f"[{rel_path}] Docker image not found: {image} ({msg})")
                report["failed"].append({"egg": str(rel_path), "image": image, "error": msg})

            report["checked"].append({"egg": str(rel_path), "image": image, "exists": exists})

    # Save report
    report_path = REPO_ROOT / "docker-validation-report.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)

    if warnings:
        for w in warnings:
            print_warning(w)

    print_info(f"Docker validation report saved to: {report_path}")
    return len(errors) == 0, errors

# =============================================================================
# Branding Validation
# =============================================================================

def validate_branding() -> Tuple[bool, List[str]]:
    """Check that all eggs have proper branding in README.md."""
    errors = []
    warnings = []
    eggs = find_all_eggs()

    print_info(f"Checking branding for {len(eggs)} egg(s)...")

    for egg_path in eggs:
        rel_path = egg_path.relative_to(REPO_ROOT)
        readme_path = egg_path / "README.md"

        if not readme_path.exists():
            errors.append(f"[{rel_path}] Missing README.md")
            continue

        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            errors.append(f"[{rel_path}] Failed to read README.md: {e}")
            continue

        # Check for mandatory original project attribution
        if CREATOR_NAME not in content:
            errors.append(f"[{rel_path}] Missing mandatory creator attribution: '{CREATOR_NAME}'")
        else:
            # Check if it's in the proper format
            if "Original Project" not in content and "Created by" not in content:
                warnings.append(f"[{rel_path}] Creator attribution found but not in standard format")

        # Check for contributor branding section (optional but recommended)
        if "Egg Contributor" not in content:
            warnings.append(f"[{rel_path}] No 'Egg Contributor' section (optional but recommended)")

    # Also check main README
    main_readme = REPO_ROOT / "README.md"
    if main_readme.exists():
        with open(main_readme, 'r', encoding='utf-8') as f:
            content = f.read()
        if CREATOR_NAME not in content:
            errors.append("[Root README] Missing creator attribution")
    else:
        errors.append("[Root README] Missing README.md")

    if warnings:
        for w in warnings:
            print_warning(w)

    return len(errors) == 0, errors

# =============================================================================
# Single Egg Validation
# =============================================================================

def validate_single_egg(egg_path: Path) -> Tuple[bool, List[str]]:
    """Validate a single egg directory."""
    errors = []

    if not egg_path.exists():
        errors.append(f"Egg path does not exist: {egg_path}")
        return False, errors

    if not egg_path.is_dir():
        errors.append(f"Egg path is not a directory: {egg_path}")
        return False, errors

    egg_json = egg_path / "egg.json"
    if not egg_json.exists():
        errors.append(f"Missing egg.json in: {egg_path}")
        return False, errors

    # Validate egg.json
    valid, json_errors, _ = validate_egg_json(egg_path)
    errors.extend(json_errors)

    # Validate README
    readme = egg_path / "README.md"
    if not readme.exists():
        errors.append("Missing README.md")
    else:
        with open(readme, 'r', encoding='utf-8') as f:
            content = f.read()
        if CREATOR_NAME not in content:
            errors.append(f"README.md missing creator attribution: '{CREATOR_NAME}'")

    # Validate CHANGELOG
    changelog = egg_path / "CHANGELOG.md"
    if not changelog.exists():
        errors.append("Missing CHANGELOG.md (recommended)")

    return len(errors) == 0, errors

# =============================================================================
# Main
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Validate Just Pterodactyl Eggs repository",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/validate.py                    # Run all validations
  python scripts/validate.py --structure        # Validate repository structure
  python scripts/validate.py --eggs             # Validate all egg.json files
  python scripts/validate.py --docker           # Check Docker images
  python scripts/validate.py --duplicates       # Check duplicate IDs
  python scripts/validate.py --branding         # Check branding
  python scripts/validate.py --egg categories/languages/python-3.11
        """
    )

    parser.add_argument("--structure", action="store_true", help="Validate repository structure")
    parser.add_argument("--eggs", action="store_true", help="Validate all egg.json files")
    parser.add_argument("--docker", action="store_true", help="Validate Docker image availability")
    parser.add_argument("--duplicates", action="store_true", help="Check for duplicate egg IDs")
    parser.add_argument("--branding", action="store_true", help="Check branding compliance")
    parser.add_argument("--egg", type=str, help="Validate a specific egg directory")
    parser.add_argument("--all", action="store_true", help="Run all validations (default)")

    args = parser.parse_args()

    # If no specific flags, run all
    run_all = args.all or not (args.structure or args.eggs or args.docker or args.duplicates or args.branding or args.egg)

    all_passed = True
    all_errors = []

    print_header("Just Pterodactyl Eggs - Validation")
    print_info(f"Repository: {REPO_ROOT}")
    print_info(f"Creator: {CREATOR_NAME}")

    # Structure validation
    if run_all or args.structure:
        print_header("1. Repository Structure Validation")
        valid, errors = validate_structure()
        if valid:
            print_success("Repository structure is valid")
        else:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                print_error(err)

    # Egg JSON validation
    egg_data = {}
    if run_all or args.eggs or args.duplicates:
        print_header("2. Egg JSON Validation")
        valid, errors, egg_data = validate_all_eggs()
        if valid:
            print_success("All egg.json files are valid")
        else:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                print_error(err)

    # Duplicate check
    if run_all or args.duplicates:
        print_header("3. Duplicate ID Check")
        if not egg_data:
            _, _, egg_data = validate_all_eggs()
        valid, errors = check_duplicates(egg_data)
        if valid:
            print_success("No duplicate egg names or IDs found")
        else:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                print_error(err)

    # Docker validation
    if run_all or args.docker:
        print_header("4. Docker Image Validation")
        valid, errors = validate_docker_images()
        if valid:
            print_success("All Docker images are available")
        else:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                print_error(err)

    # Branding validation
    if run_all or args.branding:
        print_header("5. Branding Compliance Check")
        valid, errors = validate_branding()
        if valid:
            print_success("All branding requirements met")
        else:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                print_error(err)

    # Single egg validation
    if args.egg:
        print_header(f"6. Single Egg Validation: {args.egg}")
        egg_path = Path(args.egg)
        if not egg_path.is_absolute():
            egg_path = REPO_ROOT / egg_path
        valid, errors = validate_single_egg(egg_path)
        if valid:
            print_success(f"Egg '{args.egg}' is valid")
        else:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                print_error(err)

    # Summary
    print_header("Validation Summary")
    if all_passed:
        print_success("All validations passed!")
        return 0
    else:
        print_error(f"Validation failed with {len(all_errors)} error(s):")
        for err in all_errors:
            print_error(f"  - {err}")
        return 1

if __name__ == "__main__":
    sys.exit(main())