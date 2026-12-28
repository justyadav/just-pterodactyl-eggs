#!/usr/bin/env python3
"""Add JUST YADAV banner to all eggs - both installation script and embedded start.sh."""

import json
import os
import re

# The JUST YADAV banner to add
YADAV_BANNER = "echo ' JUST YADAV '"

CATEGORIES_DIR = "categories"

def add_banner_to_all_starts(egg_path):
    """Add JUST YADAV banner to installation script AND embedded start.sh."""
    
    with open(egg_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    egg = json.loads(content)
    
    # Check if scripts exist
    scripts = egg.get('scripts', {})
    installation = scripts.get('installation', {})
    script = installation.get('script', '')
    
    if not script:
        return False
    
    modified = False
    
    # 1. Add banner to installation script (at the beginning, after shebang if present)
    if "' JUST YADAV '" not in script:
        # Check if shebang exists
        if script.startswith('#!/bin/'):
            # Find end of shebang
            lines = script.split('\n')
            insert_pos = 0
            for i, line in enumerate(lines):
                if line.startswith('#!'):
                    insert_pos = i + 1
                else:
                    break
            lines.insert(insert_pos, YADAV_BANNER)
            script = '\n'.join(lines)
            modified = True
        else:
            # No shebang, add at beginning
            script = YADAV_BANNER + '\n' + script
            modified = True
    
    # 2. Add banner to embedded start.sh (after #!/bin/sh)
    if 'cat > /mnt/server/start.sh' in script and "' JUST YADAV '" not in script[script.find('cat > /mnt/server/start.sh'):]:
        # Find the start.sh creation block
        start_marker = "cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n"
        pos = script.find(start_marker)
        
        if pos != -1:
            insert_pos = pos + len(start_marker)
            # Check if banner already there
            if script[insert_pos:insert_pos+len(YADAV_BANNER)] != YADAV_BANNER:
                # Add banner
                script = script[:insert_pos] + YADAV_BANNER + "\n" + script[insert_pos:]
                modified = True
    
    if modified:
        installation['script'] = script
        scripts['installation'] = installation
        egg['scripts'] = scripts
        
        with open(egg_path, 'w', encoding='utf-8') as f:
            json.dump(egg, f, indent=2)
            f.write('\n')
        return True
    
    return False  # Already has banner

def main():
    updated = 0
    skipped = 0
    
    for root, dirs, files in os.walk(CATEGORIES_DIR):
        for file in files:
            if file.endswith('.json'):
                egg_path = os.path.join(root, file)
                try:
                    if add_banner_to_all_starts(egg_path):
                        print(f"Updated {egg_path}")
                        updated += 1
                    else:
                        skipped += 1
                except Exception as e:
                    print(f"Error processing {egg_path}: {e}")
                    skipped += 1
    
    print(f"\n=== Summary ===")
    print(f"Updated: {updated}")
    print(f"Skipped (already has banner): {skipped}")

if __name__ == '__main__':
    main()