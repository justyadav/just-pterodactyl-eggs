#!/usr/bin/env python3
import json
egg = json.load(open('categories/game-servers/minecraft-paper/minecraft-paper.json'))
script = egg['scripts']['installation']['script']
# Find the start.sh creation block
import re
pattern = r"cat > /mnt/server/start\.sh << 'STARTEOF'.*?STARTEOF"
match = re.search(pattern, script, re.DOTALL)
if match:
    print('Found start.sh block:')
    print(match.group(0))
else:
    print('Not found')