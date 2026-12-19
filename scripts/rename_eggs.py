#!/usr/bin/env python3
"""
Script to rename eggs according to their categories and update author email.
"""

import json
import os
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
CATEGORIES_DIR = REPO_ROOT / "categories"

# Category directory name -> Display name mapping
CATEGORY_DISPLAY_NAMES = {
    "databases": "Databases",
    "discord-bots": "Discord Bots",
    "game-servers": "Game Servers",
    "languages": "Programming Languages",
    "telegram-bots": "Telegram Bots",
    "utility-monitoring": "Utility & Monitoring",
    "web-hosting": "Web Hosting",
}

# Old author to new author
OLD_AUTHOR = "support@arixbyte.com (YADUVANSHI1816_)"
NEW_AUTHOR = "manish@arixbyte.com"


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
                eggs.append({
                    "path": egg_dir,
                    "category": category_dir.name,
                    "egg_name": egg_dir.name
                })
    return sorted(eggs, key=lambda x: (x["category"], x["egg_name"]))


def update_egg(egg_info):
    """Update a single egg's author and name."""
    egg_path = egg_info["path"]
    category = egg_info["category"]
    egg_json_path = egg_path / "egg.json"

    try:
        with open(egg_json_path, 'r', encoding='utf-8') as f:
            egg_data = json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to read {egg_json_path}: {e}")
        return False

    # Update author
    old_author = egg_data.get("author", "")
    if OLD_AUTHOR in old_author:
        egg_data["author"] = NEW_AUTHOR
        print(f"  [AUTHOR] Updated: {old_author} -> {NEW_AUTHOR}")
    else:
        print(f"  [AUTHOR] Skipped (already different): {old_author}")

    # Update name - prefix with category display name
    old_name = egg_data.get("name", "")
    category_display = CATEGORY_DISPLAY_NAMES.get(category, category.title())

    # Extract the core name (remove "Database", "Bot", "Server", etc. suffixes if redundant)
    # Keep the original descriptive name but prefix with category
    if not old_name.startswith(category_display):
        new_name = f"{category_display} - {old_name}"
        egg_data["name"] = new_name
        print(f"  [NAME] Updated: {old_name} -> {new_name}")
    else:
        print(f"  [NAME] Already prefixed: {old_name}")

    # Update description to reflect new author
    old_desc = egg_data.get("description", "")
    if OLD_AUTHOR in old_desc:
        new_desc = old_desc.replace(OLD_AUTHOR, NEW_AUTHOR)
        egg_data["description"] = new_desc
        print(f"  [DESC] Updated author in description")
    elif "YADUVANSHI1816_" in old_desc and "support@arixbyte.com" not in old_desc:
        # If only the username is in description, replace with new email
        new_desc = old_desc.replace("YADUVANSHI1816_", NEW_AUTHOR)
        egg_data["description"] = new_desc
        print(f"  [DESC] Updated username in description")

    # Write back
    try:
        with open(egg_json_path, 'w', encoding='utf-8') as f:
            json.dump(egg_data, f, indent=2)
            f.write('\n')  # Add trailing newline
        return True
    except Exception as e:
        print(f"[ERROR] Failed to write {egg_json_path}: {e}")
        return False


def main():
    print("=" * 60)
    print("  Just Pterodactyl Eggs - Rename & Author Update")
    print("=" * 60)
    print(f"Repository: {REPO_ROOT}")
    print(f"Old Author: {OLD_AUTHOR}")
    print(f"New Author: {NEW_AUTHOR}")
    print()

    eggs = find_all_eggs()
    print(f"Found {len(eggs)} egg(s) to process\n")

    success_count = 0
    for egg_info in eggs:
        rel_path = egg_info["path"].relative_to(REPO_ROOT)
        print(f"Processing: {rel_path}")
        if update_egg(egg_info):
            success_count += 1
        print()

    print("=" * 60)
    print(f"  Completed: {success_count}/{len(eggs)} eggs updated")
    print("=" * 60)


if __name__ == "__main__":
    main()