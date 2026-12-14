# Minecraft Paper Server Egg

Pterodactyl Panel egg for running high-performance Minecraft Paper server (`itzg/minecraft-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- PaperMC high-performance fork (optimized Spigot)
- Automatic version downloading
- Plugin support via `/data/plugins`
- World management via `/data/world`

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `EULA=TRUE` to accept Minecraft EULA.
3. Configure memory (`SERVER_MEMORY`) and version (`VERSION`).
4. Start server and connect via IP:25565.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| VERSION | Minecraft version (latest, 1.20.4, etc.) | latest |
| TYPE | Server type (fixed: PAPER) | PAPER |
| SERVER_MEMORY | Memory allocation | 2G |
| EULA | Accept EULA (must be TRUE) | TRUE |
| DIFFICULTY | Server difficulty | easy |
| GAMEMODE | Default gamemode | survival |
| MOTD | Message of the day | Paper Server by Ultimate Pterodactyl Eggs |
| ONLINE_MODE | Enable authentication | TRUE |
| MAX_PLAYERS | Maximum players | 20 |

## Notes
- Data persists in `/data` mount (worlds, plugins, configs).
- Place plugins in `/data/plugins` directory.
- Paper supports Spigot/Bukkit plugins.
- For production, allocate at least 4G memory.