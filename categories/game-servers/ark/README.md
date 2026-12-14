# ARK: Survival Evolved Server Egg

Pterodactyl Panel egg for running ARK: Survival Evolved dedicated server (`hermsi/ark-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- ARK dedicated server (official Studio Wildcard build)
- Multiple map support (TheIsland, TheCenter, ScorchedEarth, Ragnarok, Aberration, Extinction, Valguero, Genesis, CrystalIsles, LostIsland, Fjordur)
- Automatic updates via SteamCMD with arkmanager
- RCON for remote administration
- Cluster support via shared save directory
- Mod support via GAME_MOD_IDS
- Crossplay support (Epic/Steam)
- Configurable backup on start/stop

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `SESSION_NAME`, `SERVER_MAP`, `ADMIN_PASSWORD`, optionally `SERVER_PASSWORD`.
3. Set `GAME_MOD_IDS` for workshop mods (comma-separated).
4. Set `UPDATE_ON_START=true` for auto-updates on restart.
5. Set `DISABLE_BATTLEYE=true` for crossplay compatibility.
6. Start server and connect via IP:7777 in ARK client.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| SESSION_NAME | Server session name | ARK Server |
| SERVER_MAP | Map name | TheIsland |
| SERVER_PASSWORD | Server join password | (none) |
| ADMIN_PASSWORD | Admin password | adminpass |
| MAX_PLAYERS | Maximum players | 70 |
| GAME_MOD_IDS | Workshop mod IDs (comma-separated) | (none) |
| UPDATE_ON_START | Update on start (true/false) | false |
| PRE_UPDATE_BACKUP | Backup before update (true/false) | true |
| BACKUP_ON_STOP | Backup on stop (true/false) | false |
| WARN_ON_STOP | Warn on shutdown (true/false) | true |
| ENABLE_CROSSPLAY | Enable crossplay (true/false) | false |
| DISABLE_BATTLEYE | Disable BattlEye (true/false) | true |
| GAME_CLIENT_PORT | Game client port | 7777 |
| RCON_PORT | RCON port | 27020 |
| SERVER_LIST_PORT | Steam query port | 27015 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 7777 | UDP | Game Port |
| 7778 | UDP | Raw UDP Port |
| 27015 | UDP | Query Port |
| 27020 | TCP | RCON Port |

## Notes
- Server data persists in `/app` mount.
- All 4 ports must be open in firewall.
- Maps: TheIsland, TheCenter, ScorchedEarth, Ragnarok, Aberration, Extinction, Valguero, Genesis, CrystalIsles, LostIsland, Fjordur.
- For clusters, use same `CLUSTER_ID` and shared volume across multiple servers.
- Mod support via `GAME_MOD_IDS` environment variable (comma-separated workshop IDs).
- Crossplay requires `ENABLE_CROSSPLAY=true` and `DISABLE_BATTLEYE=true`.
- Admin commands available in-game with admin password or via RCON.