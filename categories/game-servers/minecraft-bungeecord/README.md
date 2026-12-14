# Minecraft BungeeCord Proxy Egg

Pterodactyl Panel egg for running classic Minecraft BungeeCord proxy (`itzg/minecraft-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Classic proxy server (predecessor to Velocity)
- Large plugin ecosystem
- Player forwarding to backend servers
- Legacy network support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `EULA=TRUE` to accept Minecraft EULA.
3. Configure memory (`SERVER_MEMORY`) and version (`VERSION`).
4. Configure backend servers in `/data/config.yml`.
5. Start proxy and connect via IP:25577.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| VERSION | BungeeCord version (latest, 1.20-R0.1, etc.) | latest |
| TYPE | Server type (fixed: BUNGEECORD) | BUNGEECORD |
| SERVER_MEMORY | Memory allocation | 512M |
| EULA | Accept EULA (must be TRUE) | TRUE |
| ONLINE_MODE | Enable authentication forwarding | TRUE |
| MAX_PLAYERS | Maximum players | 1000 |

## Notes
- Data persists in `/data` mount (config, plugins).
- Place plugins in `/data/plugins` directory.
- Edit `/data/config.yml` to configure backend servers.
- Consider Velocity for new networks (better performance).
- Lower memory requirements than game servers.