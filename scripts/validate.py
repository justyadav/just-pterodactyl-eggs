#!/usr/bin/env python3
"""Just Pterodactyl Eggs - Validation CLI."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path
from typing import Any

from validator.checks import (
    CREATOR_NAME,
    REPO_ROOT,
    check_duplicates,
    validate_all_eggs,
    validate_branding,
    validate_docker_images,
    validate_single_egg,
    validate_structure,
)

logger = logging.getLogger("validate")


def _configure_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate Just Pterodactyl Eggs repository",
    )
    parser.add_argument("--structure", action="store_true", help="Validate repository structure")
    parser.add_argument("--eggs", action="store_true", help="Validate all egg.json files")
    parser.add_argument("--docker", action="store_true", help="Validate Docker image availability")
    parser.add_argument("--duplicates", action="store_true", help="Check for duplicate egg IDs")
    parser.add_argument("--branding", action="store_true", help="Check branding compliance")
    parser.add_argument("--egg", type=str, help="Validate a specific egg directory")
    parser.add_argument("--all", action="store_true", help="Run all validations (default)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run requested repository validations and return exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    _configure_logging(args.verbose)

    run_all = args.all or not (
        args.structure
        or args.eggs
        or args.docker
        or args.duplicates
        or args.branding
        or args.egg
    )

    all_passed = True
    all_errors: list[str] = []

    logger.info("Repository: %s | Creator: %s", REPO_ROOT, CREATOR_NAME)

    if run_all or args.structure:
        result = validate_structure(REPO_ROOT)
        if not result.ok:
            all_passed = False
            all_errors.extend(result.messages)
            for err in result.messages:
                logger.error(err)
        else:
            logger.info("Repository structure is valid")

    egg_data: dict[str, dict[str, Any]] = {}
    if run_all or args.eggs or args.duplicates:
        valid, errors, egg_data = validate_all_eggs(REPO_ROOT)
        if not valid:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                logger.error(err)
        else:
            logger.info("All %d egg.json files are valid", len(egg_data))

    if run_all or args.duplicates:
        if not egg_data:
            _, _, egg_data = validate_all_eggs(REPO_ROOT)
        valid, errors = check_duplicates(egg_data)
        if not valid:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                logger.error(err)
        else:
            logger.info("No duplicate egg names found")

    if run_all or args.docker:
        valid, errors = validate_docker_images(REPO_ROOT)
        if not valid:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                logger.error(err)
        else:
            logger.info("All Docker images are available")

    if run_all or args.branding:
        valid, errors = validate_branding(REPO_ROOT)
        if not valid:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                logger.error(err)
        else:
            logger.info("All branding requirements met")

    if args.egg:
        egg_path = Path(args.egg)
        if not egg_path.is_absolute():
            egg_path = REPO_ROOT / egg_path
        valid, errors = validate_single_egg(egg_path)
        if not valid:
            all_passed = False
            all_errors.extend(errors)
            for err in errors:
                logger.error(err)
        else:
            logger.info("Egg '%s' is valid", args.egg)

    if all_passed:
        logger.info("All validations passed!")
        return 0

    logger.error("Validation failed with %d error(s)", len(all_errors))
    return 1


if __name__ == "__main__":
    sys.exit(main())
