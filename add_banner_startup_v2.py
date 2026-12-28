#!/usr/bin/env python3
"""Add JUST YADAV banner to all egg startup scripts embedded in JSON files."""

import json
import os
import re

# The JUST YADAV banner to add
YADAV_BANNER = "echo ' JUST YADAV '"

CATEGORIES_DIR = "categories"

def add_banner_to_startup(egg_path):
    """Add JUST YADAV banner to the beginning of startup scripts embedded in egg."""
    
    with open(egg_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already has JUST YADAV in startup section (embedded start.sh)
    if "' JUST YADAV '" in content:
        return True
    
    egg = json.loads(content)
    
    # Check if scripts exist
    scripts = egg.get('scripts', {})
    installation = scripts.get('installation', {})
    script = installation.get('script', '')
    
    if not script:
        return False
    
    # Add banner to startup script - look for STARTEOF marker and add banner before it in the start.sh creation block
    if 'STARTEOF' in script:
        # The pattern to find: cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n...content...\nSTARTEOF
        # We need to insert the banner after #!/bin/sh
        
        pattern = r"cat > /mnt/server/start\.sh << 'STARTEOF'\n#!/bin/sh\n"
        replacement = "cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n" + YADAV_BANNER + "\n"
        
        new_script = re.sub(pattern, replacement, script, count=1)
        
        if new_script != script:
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
                    if add_banner_to_startup(egg_path):
                        print(f"Updated startup script in {egg_path}")
                        updated += 1
                    else:
                        skipped += 1
                except Exception as e:
                    print(f"Error processing {egg_path}: {e}")
                    skipped += 1
    
    print(f"\n=== Summary ===")
    print(f"Updated startup scripts: {updated}")
    print(f"Skipped: {skipped}")

if __name__ == '__main__':
    main()