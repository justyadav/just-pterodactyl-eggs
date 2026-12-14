# Palworld Dedicated Server Egg

Pterodactyl Panel egg for running Palworld monster-catching survival game server (`thijsvanloef/palworld-server-docker:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Palworld dedicated server (Pocketpair)
- Automatic updates via SteamCMD
- Configurable player limits (up to 32)
- Admin password for server management
- Public/private server listing

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `SERVER_NAME`, `SERVER_PASSWORD`, `ADMIN_PASSWORD`.
3. Set `MAX_PLAYERS` (recommended 16-32).
4. Set `PUBLIC=true` for public listing.
5. Start server and connect via IP:8211 in Palworld client.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| SERVER_NAME | Server name | Palworld Server |
| SERVER_DESCRIPTION | Server description | Palworld Server by Ultimate Pterodactyl Eggs |
| SERVER_PASSWORD | Server password | (none) |
| ADMIN_PASSWORD | Admin password | adminpass |
| PUBLIC | Public server (true/false) | true |
| MAX_PLAYERS | Maximum players | 32 |
| SERVER_PORT | Game port | 8211 |
| REGION | Server region | (auto) |

## Notes
- Server data persists in `/home/steam/steamcmd/palworld/Pal/Saved`.
- UDP port 8211 must be open.
- Admin commands available in-game with admin password.
- Server auto-updates on restart.
- Save interval configurable via server settings.