# Rust Dedicated Server Egg

Pterodactyl Panel egg for running Rust survival game dedicated server (`didstopia/rust-server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Rust dedicated server (official Facepunch build)
- Automatic updates via SteamCMD
- Oxide/uMod modding support
- Procedural or custom maps
- RCON for remote administration

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `HOSTNAME`, `IDENTITY`, `RCON_PASSWORD`.
3. Set `LEVEL`, `SEED`, `WORLDSIZE` for map generation.
4. Start server and connect via IP:28015 in Rust client.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| HOSTNAME | Server hostname | Rust Server |
| IDENTITY | Server identity (folder name) | rust_server |
| LEVEL | Map type | Procedural Map |
| SEED | World seed (0 for random) | 0 |
| WORLDSIZE | World size (1000-6000) | 4000 |
| MAX_PLAYERS | Maximum players | 50 |
| SERVER_PORT | Game port | 28015 |
| RCON_PORT | RCON port | 28016 |
| RCON_PASSWORD | RCON password | changeme |
| SAVEINTERVAL | Save interval in seconds | 300 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 28015 | TCP | Game Port |
| 28015 | UDP | Game Port |
| 28016 | TCP | RCON Port |

## Notes
- Server data persists in `/home/steam/server`.
- Both TCP and UDP 28015 must be open.
- RCON port (28016) for remote admin tools.
- For Oxide/uMod, install via `oxide` or `umod` in server files.
- Map wipes require changing `IDENTITY` or deleting server data.