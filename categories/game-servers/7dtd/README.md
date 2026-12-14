# 7 Days to Die Server Egg

Pterodactyl Panel egg for running 7 Days to Die zombie survival game server (`didstopia/7dtd-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- 7 Days to Die dedicated server (The Fun Pimps)
- Automatic updates via SteamCMD
- Navezgane or Random World Generation (RWG)
- Telnet and web control panel
- Configurable difficulty

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `SERVER_NAME`, `SERVER_PASSWORD`, `MAX_PLAYERS`.
3. Set `GAME_WORLD` (Navezgane or RWG) and `GAME_DIFFICULTY` (0-5).
4. Set `TELNET_PASSWORD` for remote admin.
5. Start server and connect via IP:26900 in 7 Days to Die client.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| SERVER_NAME | Server name | 7 Days to Die Server |
| SERVER_PASSWORD | Server password | (none) |
| MAX_PLAYERS | Maximum players | 8 |
| GAME_PORT | Game port | 26900 |
| TELNET_PORT | Telnet port | 8081 |
| TELNET_PASSWORD | Telnet password | telnetpass |
| GAME_WORLD | Game world (Navezgane, RWG) | RWG |
| GAME_DIFFICULTY | Difficulty (0-5) | 2 |
| CONTROL_PANEL_ENABLED | Enable web control panel | true |
| CONTROL_PANEL_PORT | Control panel port | 8080 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 26900 | UDP | Game Port |
| 26901 | UDP | Game Port +1 |
| 26902 | UDP | Game Port +2 |
| 8081 | TCP | Telnet Port |
| 8080 | TCP | Web Control Panel |

## Notes
- Server data persists in `/home/steam/7dtd/saves` and `/config`.
- UDP ports 26900-26902 must be open.
- Telnet (8081) for raw admin commands.
- Web panel (8080) for GUI administration.
- Difficulty: 0=Scavenger, 1=Adventurer, 2=Nomad, 3=Warrior, 4=Survivor, 5=Insane.