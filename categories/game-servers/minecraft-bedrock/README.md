# Minecraft Bedrock Server

High-performance Minecraft Bedrock Dedicated Server using the official `itzg/minecraft-bedrock-server` Docker image.

## Features

- ✅ Automatic version management (latest or specific version)
- ✅ EULA acceptance handling
- ✅ Full server.properties configuration via Pterodactyl variables
- ✅ Optimized for Pterodactyl Panel (PTDL_v2 format)
- ✅ Uses itzg's battle-tested Bedrock image

## Configuration

All server settings are configured via Pterodactyl's **Startup** → **Variables** tab:

| Variable | Description | Default |
|----------|-------------|---------|
| `VERSION` | Bedrock version (e.g., `1.20.80`, `latest`) | `latest` |
| `EULA` | Accept Minecraft EULA | `TRUE` |
| `SERVER_NAME` | Server display name | `Bedrock Server by Just Pterodactyl Eggs` |
| `GAMEMODE` | Default gamemode | `survival` |
| `DIFFICULTY` | Difficulty level | `easy` |
| `MAX_PLAYERS` | Max player count | `10` |
| `ONLINE_MODE` | Xbox Live auth | `TRUE` |
| `ALLOW_CHEATS` | Enable commands | `FALSE` |
| `VIEW_DISTANCE` | View distance (chunks) | `10` |
| `TICK_DISTANCE` | Tick distance (chunks) | `4` |
| `LEVEL_NAME` | World folder name | `Bedrock level` |
| `LEVEL_SEED` | World seed | *(random)* |
| `DEFAULT_PLAYER_PERMISSION_LEVEL` | New player permission | `member` |
| `TEXTUREPACK_REQUIRED` | Require resource pack | `FALSE` |
| `CONTENT_LOG_FILE_ENABLED` | Debug logging | `FALSE` |
| `COMPRESSION_THRESHOLD` | Network compression | `1` |

## Memory Management

**Do not set `SERVER_MEMORY` manually.** The egg automatically maps Pterodactyl's allocated RAM to the container via `MEMORY={{SERVER_MEMORY}}M`.

## Ports

- **Game Port**: `{{server.build.default.port}}` (UDP) - Auto-assigned by Pterodactyl
- **IPv6 Port**: Same as game port (UDP)

## Bedrock-Specific Notes

- Bedrock uses **UDP** protocol (not TCP like Java Edition)
- Ensure your Pterodactyl node allocates a **UDP** port
- Xbox Live authentication requires `ONLINE_MODE=TRUE` (default)
- Resource packs can be enforced with `TEXTUREPACK_REQUIRED=TRUE`

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yaduvanshi1816_](https://instagram.com/yaduvanshi1816_)
Discord: `yaduvanshi1816_`

Part of **Just Pterodactyl Eggs** collection.