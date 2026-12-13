# Minecraft Velocity Proxy Egg

Pterodactyl Panel egg for running high-performance Minecraft Velocity proxy (`itzg/minecraft-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Modern, high-performance proxy (successor to BungeeCord)
- Better performance and lower latency
- Plugin support via `/data/plugins`
- Player forwarding to backend servers

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `EULA=TRUE` to accept Minecraft EULA.
3. Configure memory (`SERVER_MEMORY`) and version (`VERSION`).
4. Configure backend servers in `/data/velocity.toml`.
5. Start proxy and connect via IP:25577.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| VERSION | Velocity version (latest, 3.2.0, etc.) | latest |
| TYPE | Server type (fixed: VELOCITY) | VELOCITY |
| SERVER_MEMORY | Memory allocation | 512M |
| EULA | Accept EULA (must be TRUE) | TRUE |
| ONLINE_MODE | Enable authentication forwarding | TRUE |
| MAX_PLAYERS | Maximum players | 1000 |

## Notes
- Data persists in `/data` mount (config, plugins).
- Place plugins in `/data/plugins` directory.
- Edit `/data/velocity.toml` to configure backend servers.
- Recommended over BungeeCord for new networks.
- Lower memory requirements than game servers.