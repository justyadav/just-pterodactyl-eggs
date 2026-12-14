import json
import glob

def convert_egg(old_egg):
    # Ensure meta.version exists
    if 'meta' not in old_egg:
        old_egg['meta'] = {}
    
    if 'meta' not in old_egg or 'version' not in old_egg['meta']:
        old_egg['meta']['version'] = 'PTDL_v2'
    
    # Convert docker_images to object format if needed
    if 'docker_images' in old_egg and isinstance(old_egg['docker_images'], str):
        old_egg['docker_images'] = {old_egg['docker_images']: old_egg['docker_images']}
    elif 'docker_images' in old_egg and isinstance(old_egg['docker_images'], list):
        old_egg['docker_images'] = {img: img for img in old_egg['docker_images']}
    
    # Convert environment variables to variables array
    if 'environment' in old_egg and isinstance(old_egg['environment'], dict):
        old_egg['variables'] = []
        for key, value in old_egg['environment'].items():
            # Convert key to variable name (camelCase)
            var_name = ''.join([word.capitalize() for word in re.split(r'(?<!^)[A-Z]', key)])
            var = {
                'name': var_name,
                'description': value.get('description', ''),
                'env_variable': key,
                'user_viewable': value.get('user_viewable', True),
                'user_editable': value.get('user_editable', True),
                'rules': 'nullable|string',
                'field_type': 'text'
            }
            old_egg['variables'].append(var)
        del old_egg['environment']
    
    # Ensure variables array exists
    if 'variables' not in old_egg:
        old_egg['variables'] = []
    
    # Ensure docker_images is in object format
    if 'docker_images' in old_egg:
        if isinstance(old_egg['docker_images'], str):
            old_egg['docker_images'] = {old_egg['docker_images']: old_egg['docker_images']}
        elif isinstance(old_egg['docker_images'], list):
            old_egg['docker_images'] = {img: img for img in old_egg['docker_images']}
    
    return old_egg

# Process Minecraft eggs first
for filepath in glob.glob('categories/game-servers/minecraft-*/**/egg.json', recursive=True):
    print(f"Converting: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        old_egg = json.load(f)
    
    new_egg = convert_egg(old_egg)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(new_egg, f, indent=2, ensure_ascii=False)
    
    print(f"  Done")

print("\nConverting all other eggs...")
for filepath in glob.glob('categories/**/egg.json', recursive=True):
    if 'minecraft' in filepath:
        continue
        
    print(f"Converting: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        old_egg = json.load(f)
    
    new_egg = convert_egg(old_egg)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(new_egg, f, indent=2, ensure_ascii=False)
    
    print(f"  Done")

print("\nAll eggs converted to PTDL_v2 format!")