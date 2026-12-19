#!/usr/bin/env python3
"""
Script to update author to include both new email and creator attribution.
"""

import json
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
CATEGORIES_DIR = REPO_ROOT / "categories"

# Old author to new author format - keep creator attribution
OLD_AUTHOR = "support@arixbyte.com (YADUVANSHI1816_)"
NEW_AUTHOR = "manish@arixbyte.com (YADUVANSHI1816_)"


def find_all_eggs():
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


def update_egg_author(egg_path):
    """Update a single egg's author."""
    egg_json_path = egg_path / "egg.json"

    try:
        with open(egg_json_path, 'r', encoding='utf-8') as f:
            egg_data = json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to read {egg_json_path}: {e}")
        return False

    # Update author
    old_author = egg_data.get("author", "")
    if old_author != NEW_AUTHOR:
        egg_data["author"] = NEW_AUTHOR
        print(f"  [AUTHOR] Updated: {old_author} -> {NEW_AUTHOR}")
    else:
        print(f"  [AUTHOR] Already correct: {old_author}")

    # Update description if it contains the old author pattern
    old_desc = egg_data.get("description", "")
    if OLD_AUTHOR in old_desc:
        new_desc = old_desc.replace(OLD_AUTHOR, NEW_AUTHOR)
        egg_data["description"] = new_desc
        print(f"  [DESC] Updated author in description")

    # Write back
    try:
        with open(egg_json_path, 'w', encoding='utf-8') as f:
            json.dump(egg_data, f, indent=2)
            f.write('\n')
        return True
    except Exception as e:
        print(f"[ERROR] Failed to write {egg_json_path}: {e}")
        return False


def main():
    print("=" * 60)
    print("  Just Pterodactyl Eggs - Author Update")
    print("=" * 60)
    print(f"Old Author: {OLD_AUTHOR}")
    print(f"New Author: {NEW_AUTHOR}")
    print()

    eggs = find_all_eggs()
    print(f"Found {len(eggs)} egg(s) to process\n")

    success_count = 0
    for egg_path in eggs:
        rel_path = egg_path.relative_to(REPO_ROOT)
        print(f"Processing: {rel_path}")
        if update_egg_author(egg_path):
            success_count += 1
        print()

    print("=" * 60)
    print(f"  Completed: {success_count}/{len(eggs)} eggs updated")
    print("=" * 60)


if __name__ == "__main__":
    main()