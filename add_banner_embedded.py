#!/usr/bin/env python3
"""Add JUST YADAV banner to the embedded start.sh scripts in all egg JSON files."""

import json
import os
import re

# The JUST YADAV banner to add
YADAV_BANNER = "echo ' JUST YADAV '"

CATEGORIES_DIR = "categories"

def add_banner_to_embedded_startsh(egg_path):
    """Add JUST YADAV banner to the embedded start.sh in egg installation script."""
    
    with open(egg_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already has JUST YADAV in start.sh section
    if "' JUST YADAV '" in content:
        return True
    
    egg = json.loads(content)
    
    # Check if scripts exist
    scripts = egg.get('scripts', {})
    installation = scripts.get('installation', {})
    script = installation.get('script', '')
    
    if not script:
        return False
    
    # Pattern: cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n...content...\nSTARTEOF
    # Add banner after #!/bin/sh
    
    # Find the start.sh block and insert banner after shebang
    pattern = r"(cat > /mnt/server/start\.sh << 'STARTEOF'\n#!/bin/sh\n)"
    match = re.search(pattern, script)
    
    if match:
        replacement = match.group(1) + YADAV_BANNER + "\n"
        new_script = script[:match.start()] + replacement + script[match.end():]
        
        installation['script'] = new_script
        scripts['installation'] = installation
        egg['scripts'] = scripts
        
        with open(egg_path, 'w', encoding='utf-8') as f:
            json.dump(egg, f, indent=2)
            f.write('\n')
        return True
    
    return False

def main():
    updated = 0
    skipped = 0
    
    for root, dirs, files in os.walk(CATEGORIES_DIR):
        for file in files:
            if file.endswith('.json'):
                egg_path = os.path.join(root, file)
                try:
                    if add_banner_to_embedded_startsh(egg_path):
                        print(f"Updated embedded start.sh in {egg_path}")
                        updated += 1
                    else:
                        skipped += 1
                except Exception as e:
                    print(f"Error processing {egg_path}: {e}")
                    skipped += 1
    
    print(f"\n=== Summary ===")
    print(f"Updated embedded start.sh scripts: {updated}")
    print(f"Skipped: {skipped}")

if __name__ == '__main__':
    main()