#!/usr/bin/env python3
"""Add JUST YADAV banner to the embedded start.sh scripts in all egg JSON files.

This script adds the banner INSIDE the start.sh creation block, after the shebang.
"""

import json
import os

# The JUST YADAV banner to add
YADAV_BANNER = "echo ' JUST YADAV '"

CATEGORIES_DIR = "categories"

def add_banner_to_embedded_startsh(egg_path):
    """Add JUST YADAV banner to the embedded start.sh in egg installation script."""
    
    with open(egg_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already has JUST YADAV in start.sh section (inside the start.sh block)
    # The embedded start.sh has the pattern: cat > /mnt/server/start.sh...\n#!/bin/sh\necho 'JUST YADAV'...
    # We need to check if the banner is in the EMBEDDED start.sh, not just the installation script
    
    # Look for the pattern that indicates banner is in embedded start.sh
    embedded_pattern = "cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n" + YADAV_BANNER + "\n"
    
    if embedded_pattern in content:
        return True  # Already has banner in embedded start.sh
    
    egg = json.loads(content)
    
    # Check if scripts exist
    scripts = egg.get('scripts', {})
    installation = scripts.get('installation', {})
    script = installation.get('script', '')
    
    if not script:
        return False
    
    # We need to add banner to the EMBEDDED start.sh
    # Find the pattern: cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n...
    # and insert the banner after #!/bin/sh\n
    
    # Find the start.sh creation block
    start_marker = "cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n"
    pos = script.find(start_marker)
    
    if pos != -1:
        insert_pos = pos + len(start_marker)
        
        # Check if banner already there
        if script[insert_pos:insert_pos+len(YADAV_BANNER)] != YADAV_BANNER:
            # Add banner
            new_script = script[:insert_pos] + YADAV_BANNER + "\n" + script[insert_pos:]
            
            installation['script'] = new_script
            scripts['installation'] = installation
            egg['scripts'] = scripts
            
            with open(egg_path, 'w', encoding='utf-8') as f:
                json.dump(egg, f, indent=2)
                f.write('\n')
            return True
        else:
            return True  # Already has banner
    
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