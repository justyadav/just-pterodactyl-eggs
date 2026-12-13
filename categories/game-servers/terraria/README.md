# Terraria Server Egg

Pterodactyl Panel egg for running Terraria 2D sandbox adventure game server (`beardedio/terraria:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Terraria dedicated server (vanilla)
- Auto-world generation
- Configurable difficulty (Classic/Expert/Master/Journey)
- Password protection support
- World persistence

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `WORLD` name (with .wld extension), `MAX_PLAYERS`, `PORT`, and `PASSWORD`.
3. Set `DIFFICULTY` (0=Classic, 1=Expert, 2=Master, 3=Journey).
4. Set `AUTOCREATE` for new worlds (1=Small, 2=Medium, 3=Large).
5. Start server and connect via IP:7777 in Terraria multiplayer menu.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| WORLD | World filename (with .wld extension) | world.wld |
| MAX_PLAYERS | Maximum players | 8 |
| PORT | Server port | 7777 |
| PASSWORD | Server password | (none) |
| MOTD | Message of the day | Terraria Server by Ultimate Pterodactyl Eggs |
| WORLD_NAME | World display name | My Terraria World |
| DIFFICULTY | Difficulty (0=classic, 1=expert, 2=master, 3=journey) | 0 |
| AUTOCREATE | Auto-create world size (1=small, 2=medium, 3=large) | 3 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 7777 | TCP | Game Port |

## Notes
- World data and config persist in `/config` mount.
- For tModLoader, use a different specialized egg (e.g., `beardedio/terraria:tmodloader-latest`).
- Journey mode requires world created with Journey difficulty.
- Server saves world on stop.