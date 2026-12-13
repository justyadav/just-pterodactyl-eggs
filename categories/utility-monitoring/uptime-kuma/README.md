# Uptime Kuma Egg

Pterodactyl Panel egg for running Uptime Kuma self-hosted monitoring tool (`louislam/uptime-kuma:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Self-hosted monitoring with beautiful status page
- HTTP(s), TCP, Ping, DNS, Push, Steam Game Server, Docker Container monitoring
- Multiple notification channels (Telegram, Discord, Email, Slack, Pushover, etc.)
- Status page with custom domains
- Multi-language support
- 2FA support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `PORT` (default 3001) and `TZ`.
3. For SQLite (default): no additional config needed.
4. For MySQL/PostgreSQL: set `DB_TYPE`, `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`.
5. Start server and access Web UI at `http://your-server:3001`.
6. Create admin account on first visit.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| TZ | Timezone | UTC |
| PORT | HTTP port | 3001 |
| DB_TYPE | Database type (sqlite3, mysql, postgresql) | sqlite3 |
| DB_HOST | Database host (MySQL/PostgreSQL) | (none) |
| DB_PORT | Database port (MySQL/PostgreSQL) | 3306 |
| DB_USER | Database user (MySQL/PostgreSQL) | (none) |
| DB_PASSWORD | Database password (MySQL/PostgreSQL) | (none) |
| DB_NAME | Database name (MySQL/PostgreSQL) | (none) |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 3001 | TCP | Web UI |

## Notes
- Data persists in `/app/data` mount (SQLite database, config).
- Default uses SQLite - no external database required.
- For production, consider MySQL/PostgreSQL for better performance.
- Reverse proxy recommended for HTTPS (nginx, Caddy, Traefik).
- Supports ARM64 and AMD64 architectures.