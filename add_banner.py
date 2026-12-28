#!/usr/bin/env python3
"""Add JUST YADAV banner to all egg installation scripts."""

import json
import os
import glob

# The JUST YADAV banner to add
YADAV_BANNER = "echo ' JUST YADAV '"

# Categories and their egg directories
CATEGORIES_DIR = "categories"

def add_banner_to_egg(egg_path):
    """Add JUST YADAV banner to the beginning of an egg's installation script."""
    with open(egg_path, 'r', encoding='utf-8') as f:
        egg = json.load(f)
    
    # Check if installation script exists
    scripts = egg.get('scripts', {})
    installation = scripts.get('installation', {})
    script = installation.get('script', '')
    
    if not script:
        #print(f"No installation script in {egg_path}")
        return False
    
    # Check if banner already added
    if 'JUST YADAV' in script:
        return True
    
    # Add the banner at the start of the script
    # Look for shebang
    lines = script.split('\n')
    insert_pos = 0
    
    if lines and lines[0].startswith('#!'):
        insert_pos = 1  # After shebang
    else:
        insert_pos = 0
    
    # Insert the banner
    new_lines = lines[:insert_pos] + [YADAV_BANNER] + lines[insert_pos:]
    new_script = '\n'.join(new_lines)
    
    # Update the script
    installation['script'] = new_script
    scripts['installation'] = installation
    egg['scripts'] = scripts
    
    # Write back
    with open(egg_path, 'w', encoding='utf-8') as f:
        json.dump(egg, f, indent=2)
        f.write('\n')
    
    print(f"Updated {egg_path}")
    return True

def main():
    updated = 0
    skipped = 0
    
    # Walk through categories directory
    for root, dirs, files in os.walk(CATEGORIES_DIR):
        for file in files:
            if file.endswith('.json'):
                egg_path = os.path.join(root, file)
                try:
                    if add_banner_to_egg(egg_path):
                        updated += 1
                    else:
                        skipped += 1
                except Exception as e:
                    print(f"Error processing {egg_path}: {e}")
                    skipped += 1
    
    print(f"\n=== Summary ===")
    print(f"Updated: {updated}")
    print(f"Skipped: {skipped}")

if __name__ == '__main__':
    main()
