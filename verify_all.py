#!/usr/bin/env python3
import json
egg = json.load(open('categories/game-servers/minecraft-vanilla/minecraft-vanilla.json'))
script = egg['scripts']['installation']['script']

print("=== Minecraft Vanilla ===")
print("Has banner in installation:", "' JUST YADAV '" in script[:500])

lines = script.split('\\n')
for i, line in enumerate(lines):
    if 'cat > /mnt/server/start.sh' in line:
        start_block = '\\n'.join(lines[i:i+10])
        has_banner = "' JUST YADAV '" in start_block
        print(f"Has banner in embedded start.sh: {has_banner}")
        if has_banner:
            print("First 5 lines of embedded start.sh:")
            for j in range(10):
                if j < len(lines[i:i+10]):
                    print(f"  {lines[i+j][:80]}")
        break

# Also check nginx (web-hosting)
egg2 = json.load(open('categories/web-hosting/nginx/nginx.json'))
script2 = egg2['scripts']['installation']['script']
print("\\n=== Nginx ===")
print("Has banner in installation:", "' JUST YADAV '" in script2[:500])

lines2 = script2.split('\\n')
for i, line in enumerate(lines2):
    if 'cat > /mnt/server/start.sh' in line:
        start_block = '\\n'.join(lines2[i:i+10])
        has_banner = "' JUST YADAV '" in start_block
        print(f"Has banner in embedded start.sh: {has_banner}")
        break