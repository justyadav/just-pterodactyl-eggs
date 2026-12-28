#!/usr/bin/env python3
import json
egg = json.load(open('categories/game-servers/minecraft-paper/minecraft-paper.json'))
script = egg['scripts']['installation']['script']

# Simple string search
search_pattern = "cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n"
pos = script.find(search_pattern)

if pos != -1:
    insert_pos = pos + len(search_pattern)
    print(f"Content before insert position: {repr(script[insert_pos:insert_pos+200])}")
    
    # Check if JUST YADAV is there
    if "' JUST YADAV '" in script:
        print("JUST YADAV banner IS present")
    else:
        print("JUST YADAV banner NOT present")
        
    # Show full start.sh block
    pattern2 = r"cat > /mnt/server/start\.sh << 'STARTEOF'.*?STARTEOF"
    import re
    match = re.search(pattern2, script, re.DOTALL)
    if match:
        with open('C:/Users/MANISH/ultimate-pterodactyl-eggs/output.txt', 'w') as f:
            f.write('start.sh block:\n\n')
            f.write(match.group(0))
        print("Written to output.txt")