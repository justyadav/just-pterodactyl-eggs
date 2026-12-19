#!/usr/bin/env python3
import json
from pathlib import Path

REPO_ROOT = Path(r'C:\Users\MANISH\ultimate-pterodactyl-eggs')
CATEGORIES_DIR = REPO_ROOT / "categories"
NEW_AUTHOR = "manish@arixbyte.com"

def find_eggs():
    eggs = []
    for cat_dir in CATEGORIES_DIR.iterdir():
        if not cat_dir.is_dir():
            continue
        for egg_dir in cat_dir.iterdir():
            if egg_dir.is_dir() and (egg_dir / "egg.json").exists():
                eggs.append(egg_dir)
    return sorted(eggs)

updated = 0
for egg_dir in find_eggs():
    egg_json = egg_dir / "egg.json"
    with open(egg_json, 'r') as f:
        data = json.load(f)
    if data.get("author") != NEW_AUTHOR:
        data["author"] = NEW_AUTHOR
        with open(egg_json, 'w') as f:
            json.dump(data, f, indent=2)
            f.write('\n')
        print(f"Updated: {egg_dir.relative_to(REPO_ROOT)}")
        updated += 1
print(f"\nDone - Updated {updated} egg(s)")