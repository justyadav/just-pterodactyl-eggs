#!/usr/bin/env python3
import json
egg = json.load(open('categories/game-servers/minecraft-paper/minecraft-paper.json'))
script = egg['scripts']['installation']['script']

# Simple string search
search_pattern = "cat > /mnt/server/start.sh << 'STARTEOF'\n#!/bin/sh\n"
pos = script.find(search_pattern)
print(f"Pattern found at position: {pos}")

if pos != -1:
    print("Found pattern!")
    print(f"Content after pattern: {repr(script[pos:pos+200])}")
else:
    # Try to find just the shebang
    pos2 = script.find('#!/bin/sh')
    print(f"#!/bin/sh found at: {pos2}")
    if pos2 != -1:
        print(f"Context: {repr(script[pos2-50:pos2+100])}")