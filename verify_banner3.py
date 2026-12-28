#!/usr/bin/env python3
import json
egg = json.load(open('categories/databases/clickhouse/clickhouse.json'))
script = egg['scripts']['installation']['script']

# Show lines around the start.sh creation block
lines = script.split('\\n')
for i, line in enumerate(lines):
    if 'cat > /mnt/server/start.sh' in line:
        print(f"=== Installation script header ===")
        for j in range(0, min(10, len(lines))):
            print(f"Line {j}: {lines[j]}")
        print(f"\\n=== Starting ClickHouse installation ===")
        for j in range(i, min(i+10, len(lines))):
            print(f"Line {j}: {lines[j]}")
        break