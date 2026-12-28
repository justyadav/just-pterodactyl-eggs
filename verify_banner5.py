#!/usr/bin/env python3
import json
egg = json.load(open('categories/game-servers/7dtd/7dtd.json'))
script = egg['scripts']['installation']['script']

print("=== 7dtd Installation script header ===")
lines = script.split('\\n')
for j in range(0, min(15, len(lines))):
    print(f"Line {j}: {lines[j]}")

# Find start.sh
for i, line in enumerate(lines):
    if 'cat > /mnt/server/start.sh' in line:
        print(f"\\n=== 7dtd start.sh block ===")
        for j in range(i, min(i+10, len(lines))):
            print(f"Line {j}: {lines[j]}")
        break