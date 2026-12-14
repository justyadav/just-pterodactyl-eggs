# Minecraft Vanilla Server Egg

Pterodactyl Panel egg for running official Minecraft Vanilla server (`itzg/minecraft-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Official Mojang vanilla server
- No mods/plugins support (pure vanilla)
- Automatic version downloading
- Snapshot version support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `EULA=TRUE` to accept Minecraft EULA.
3. Configure memory (`SERVER_MEMORY`) and version (`VERSION`).
3. Start server and connect via IP:25565.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| VERSION | Minecraft version (latest, 1.20.4, snapshot) | latest |
| TYPE | Server type (fixed: VANILLA) | VANILLA |
| SERVER_MEMORY | Memory allocation | 1G |
| EULA | Accept EULA (must be TRUE) | TRUE |
| DIFFICULTY | Server difficulty | easy |
| GAMEMODE | Default gamemode | survival |
| MOTD | Message of the day | Vanilla Server by Ultimate Pterodactyl Eggs |
| ONLINE_MODE | Enable authentication | TRUE |
| MAX_PLAYERS | Maximum players | 20 |

## Notes
- Data persists in `/data` mount (worlds, configs).
- No plugin or mod support (use Paper/Fabric/Forge for that).
- Lower memory requirements than modded servers.
- Supports snapshot versions for testing.