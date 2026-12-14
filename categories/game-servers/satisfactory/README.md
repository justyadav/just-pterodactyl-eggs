# Satisfactory Dedicated Server Egg

Pterodactyl Panel egg for running Satisfactory factory building game server (`wolveix/satisfactory-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Satisfactory dedicated server (Coffee Stain Studios)
- Automatic updates via SteamCMD
- Configurable game/query/beacon ports
- Admin password for server management
- Save game persistence

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `SERVER_NAME`, `ADMIN_PASSWORD`.
3. Set `GAME_PORT`, `QUERY_PORT`, `BEACON_PORT` if needed.
4. Start server and connect via IP:7777 in Satisfactory client.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| GAME_PORT | Game port | 7777 |
| QUERY_PORT | Query port | 7777 |
| BEACON_PORT | Beacon port | 15777 |
| SERVER_NAME | Server name | Satisfactory Server |
| ADMIN_PASSWORD | Admin password | adminpass |
| FACTORY_TICK_RATE | Factory tick rate | 30 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 7777 | UDP | Game/Query Port |
| 15777 | UDP | Beacon Port |

## Notes
- Server data persists in `/home/steam/server/FactoryGame/Saved`.
- UDP ports 7777 and 15777 must be open.
- Admin commands available in-game with admin password.
- Server auto-updates on restart.
- First run generates default save; subsequent runs load latest.
- Mod support via Satisfactory Mod Manager (SMM) - manual install required.