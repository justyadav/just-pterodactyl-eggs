import os

base_path = r'C:\Users\MANISH\ultimate-pterodactyl-eggs'

new_section = """## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`"""

for root, dirs, files in os.walk(base_path):
    for file in files:
        if file == 'README.md':
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '## Original Project' in content and '## Egg Contributor' not in content:
                new_content = content.replace('## Original Project', new_section)
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f'Updated: {filepath}')