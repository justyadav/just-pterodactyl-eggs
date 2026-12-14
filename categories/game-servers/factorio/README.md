# Factorio Server Egg

Pterodactyl Panel egg for running Factorio factory automation game server (`factoriotools/factorio:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Factorio dedicated server (Wube Software)
- Automatic updates (stable/experimental branches)
- Mod support via `/data/mods`
- Scenario/map support
- Admin/whitelist/banlist management

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `SERVER_NAME`, `MAX_PLAYERS`, `GAME_PASSWORD`.
3. Set `VISIBILITY` (public, lan, hidden).
4. Place mods in `/data/mods` directory.
5. Start server and connect via IP:34197 in Factorio client.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| PORT | Game port | 34197 |
| SERVER_NAME | Server name | Factorio Server |
| SERVER_DESCRIPTION | Server description | Factorio Server by Ultimate Pterodactyl Eggs |
| MAX_PLAYERS | Maximum players | 65535 |
| VISIBILITY | Visibility (public, lan, hidden) | public |
| GAME_PASSWORD | Game password | (none) |
| REQUIRE_USER_VERIFICATION | Require user verification | true |
| ALLOW_COMMANDS | Allow console commands | admins-only |
| AUTOSAVE_INTERVAL | Autosave interval (minutes) | 5 |
| AUTOSAVE_SLOTS | Autosave slots | 3 |

## Notes
- Server data persists in `/data` (saves, mods, config).
- UDP port 34197 must be open.
- Place mods in `/data/mods` directory.
- Admin list in `/data/server-adminlist.json`.
- Whitelist in `/data/server-whitelist.json`.
- Banlist in `/data/server-banlist.json`.
- For headless, ensure you own Factorio on Steam (license check).