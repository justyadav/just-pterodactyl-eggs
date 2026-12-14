import json
import glob
import re

def convert_egg(old_egg):
    """
    Convert old egg format to PTDL_v2 format
    """
    # Start with a fresh PTDL_v2 structure
    new_egg = {}
    
    # Meta - REQUIRED by Pterodactyl
    new_egg['meta'] = {
        'version': 'PTDL_v2',
        'update_url': old_egg.get('update_url')
    }
    
    # Basic fields
    new_egg['name'] = old_egg.get('name', 'Unknown Egg')
    new_egg['author'] = old_egg.get('author', 'unknown@example.com')
    new_egg['description'] = old_egg.get('description', '')
    new_egg['features'] = old_egg.get('features', [])
    new_egg['file_denylist'] = old_egg.get('file_denylist', [])
    
    # Docker images - convert from array to object
    docker_images = old_egg.get('docker_images', ['debian'])
    if isinstance(docker_images, list):
        images = {}
        for img in docker_images:
            images[img] = img
        new_egg['docker_images'] = images
    elif isinstance(docker_images, str):
        new_egg['docker_images'] = {docker_images: docker_images}
    elif isinstance(docker_images, dict):
        new_egg['docker_images'] = docker_images
    else:
        new_egg['docker_images'] = {'debian': 'debian'}
    
    # Startup command
    new_egg['startup'] = old_egg.get('startup', '')
    
    # Config - PTDL_v2 format
    new_egg['config'] = {
        'config_files': '{}',
        'startup': '{\n    "done": "Done"\n}',
        'logs': '{}',
        'stop': '^^C'
    }
    
    # Scripts - only installation script needed
    install_script = ''
    install_container = 'debian'
    install_entrypoint = 'bash'
    
    if 'scripts' in old_egg and 'installation' in old_egg['scripts']:
        install = old_egg['scripts']['installation']
        install_script = install.get('script', '').strip()
        install_container = install.get('container', 'debian')
        install_entrypoint = install.get('entrypoint', 'bash')
    
    new_egg['scripts'] = {
        'installation': {
            'script': install_script,
            'container': install_container,
            'entrypoint': install_entrypoint
        }
    }
    
    # Variables - convert from environment dict to array
    env_vars = old_egg.get('environment', {})
    variables = []
    for env_key, env_value in env_vars.items():
        # Create a readable name from the env variable key
        var_name = env_key.replace('_', ' ').title()
        
        # Determine rules based on whether it's required
        rules = 'nullable|string'
        if env_value.get('user_editable', True) == False:
            rules = 'nullable|string'
        
        var = {
            'name': var_name,
            'description': env_value.get('description', ''),
            'env_variable': env_key,
            'user_viewable': env_value.get('user_viewable', True),
            'user_editable': env_value.get('user_editable', True),
            'rules': rules,
            'field_type': 'text'
        }
        variables.append(var)
    
    new_egg['variables'] = variables
    
    return new_egg

# Convert all Minecraft eggs first
print("=== Converting Minecraft eggs ===")
for filepath in glob.glob('categories/game-servers/minecraft-*/**/egg.json', recursive=True):
    print(f"Converting: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        old_egg = json.load(f)
    
    new_egg = convert_egg(old_egg)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(new_egg, f, indent=2, ensure_ascii=False)
    
    print(f"  Done")

print("\n=== Converting all other eggs ===")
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