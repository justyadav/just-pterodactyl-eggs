#!/usr/bin/env python3
import json
egg = json.load(open('categories/game-servers/minecraft-paper/minecraft-paper.json'))
script = egg['scripts']['installation']['script']
# Find the start.sh creation block
import re
pattern = r"cat > /mnt/server/start\.sh << 'STARTEOF'.*?STARTEOF"
match = re.search(pattern, script, re.DOTALL)
if match:
    with open('C:/Users/MANISH/ultimate-pterodactyl-eggs/output.txt', 'w') as f:
        f.write('Found start.sh block:\n\n')
        f.write(match.group(0))
        f.write('\n\n---END---\n')
    print('Written to output.txt')
else:
    print('Not found')