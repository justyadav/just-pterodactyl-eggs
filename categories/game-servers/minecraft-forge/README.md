# Minecraft Forge Server Egg

Pterodactyl Panel egg for running Minecraft Forge modded server (`itzg/minecraft-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Forge mod loader (classic, extensive mod support)
- Automatic Forge version downloading
- Mod support via `/data/mods`
- Large mod ecosystem compatibility

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `EULA=TRUE` to accept Minecraft EULA.
3. Configure memory (`SERVER_MEMORY`) and version (`VERSION`).
4. Place Forge mods in `/data/mods` directory.
5. Start server and connect via IP:25565.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| VERSION | Minecraft version (latest, 1.20.4, etc.) | latest |
| TYPE | Server type (fixed: FORGE) | FORGE |
| SERVER_MEMORY | Memory allocation | 4G |
| EULA | Accept EULA (must be TRUE) | TRUE |
| DIFFICULTY | Server difficulty | easy |
| GAMEMODE | Default gamemode | survival |
| MOTD | Message of the day | Forge Server by Ultimate Pterodactyl Eggs |
| ONLINE_MODE | Enable authentication | TRUE |
| MAX_PLAYERS | Maximum players | 20 |

## Notes
- Data persists in `/data` mount (worlds, mods, configs).
- Place mods in `/data/mods` directory.
- Forge typically requires more memory than Fabric/Paper.
- For production with mods, allocate at least 6-8G memory.