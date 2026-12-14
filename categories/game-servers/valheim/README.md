# Valheim Dedicated Server Egg

Pterodactyl Panel egg for running Valheim Viking survival game server (`lloesche/valheim-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Valheim dedicated server
- Automatic updates via SteamCMD
- World persistence
- Cross-platform (Linux container)

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `SERVER_NAME`, `WORLD_NAME`, and optionally `SERVER_PASSWORD`.
3. Set `PUBLIC=1` for public listing, `0` for private.
4. Start server and connect via Steam server browser or direct IP:2456.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| SERVER_NAME | Server name shown in browser | Valheim Server |
| WORLD_NAME | World save name | Dedicated |
| SERVER_PASSWORD | Server password (empty for none) | (none) |
| PUBLIC | Public server (1=yes, 0=no) | 1 |
| SERVER_PORT | Game port | 2456 |
| TZ | Timezone | UTC |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 2456 | UDP | Game Port |
| 2457 | UDP | Steam Port |
| 2458 | UDP | Steam Query Port |

## Notes
- World data persists in `/home/steam/.config/unity3d/IronGate/Valheim`.
- All 3 UDP ports must be open in firewall.
- Server auto-updates on restart.
- Admin list configurable via `/home/steam/.config/unity3d/IronGate/Valheim/adminlist.txt`.