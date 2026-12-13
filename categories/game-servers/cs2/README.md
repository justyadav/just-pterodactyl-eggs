# Counter-Strike 2 Server Egg

Pterodactyl Panel egg for running Counter-Strike 2 dedicated server (`cm2network/cs2:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- CS2 dedicated server (Source 2 engine)
- Automatic updates via SteamCMD
- Game mode support (Competitive, Casual, Deathmatch)
- RCON support for remote administration
- Workshop map support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `HOSTNAME`, `RCON_PASSWORD`, and optionally `SERVER_PASSWORD`.
3. Set `GAME_TYPE` and `GAME_MODE` for desired gameplay.
4. Start server and connect via Steam server browser or direct IP:27015.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| HOSTNAME | Server hostname | CS2 Server |
| RCON_PASSWORD | RCON password | changeme |
| SERVER_PASSWORD | Server join password | (none) |
| MAX_PLAYERS | Maximum players | 10 |
| SERVER_PORT | Game port | 27015 |
| GAME_TYPE | Game type (0=competitive, 1=casual, 2=deathmatch) | 0 |
| GAME_MODE | Game mode | 1 |
| MAP | Starting map | de_dust2 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 27015 | TCP | Game Port |
| 27015 | UDP | Game Port |
| 27020 | UDP | SourceTV Port |

## Notes
- Server data persists in `/home/steam/cs2`.
- Both TCP and UDP 27015 must be open.
- RCON password must be changed from default.
- Game modes: 0:1=Competitive, 1:0=Casual, 1:2=Deathmatch.
- Workshop maps can be added via `host_workshop_collection`.