# n8n Egg

Pterodactyl Panel egg for running n8n workflow automation tool (`n8nio/n8n:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Visual workflow builder (no-code/low-code)
- 400+ integrations (HTTP, databases, SaaS, etc.)
- Self-hosted, data privacy
- Webhook support for real-time triggers
- Execution modes: regular (in-process) or queue (Redis)
- Multiple databases: SQLite, PostgreSQL, MySQL
- Basic auth and OAuth2 support
- Custom nodes and functions

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `N8N_HOST`, `N8N_PORT` (default 5678), `N8N_PROTOCOL`.
3. Set `WEBHOOK_URL` to your public URL (required for webhooks).
4. Enable `N8N_BASIC_AUTH_ACTIVE` for security (set user/pass).
5. For SQLite (default): no additional config needed.
6. For PostgreSQL/MySQL: set `DB_TYPE` and connection details.
7. For queue mode: set `EXECUTIONS_MODE=queue` and `QUEUE_BULL_REDIS_HOST`.
8. Start server and access Web UI at `http://your-server:5678`.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| N8N_HOST | Host domain | localhost |
| N8N_PORT | HTTP port | 5678 |
| N8N_PROTOCOL | Protocol (http/https) | http |
| WEBHOOK_URL | Webhook URL | (auto) |
| N8N_BASIC_AUTH_ACTIVE | Enable basic auth | false |
| N8N_BASIC_AUTH_USER | Basic auth username | (none) |
| N8N_BASIC_AUTH_PASSWORD | Basic auth password | (none) |
| DB_TYPE | Database type (sqlite, postgres, mysql) | sqlite |
| DB_SQLITE_DATABASE | SQLite database path | /home/node/.n8n/database.sqlite |
| DB_POSTGRESDB_HOST | PostgreSQL host | (none) |
| DB_POSTGRESDB_PORT | PostgreSQL port | 5432 |
| DB_POSTGRESDB_DATABASE | PostgreSQL database | (none) |
| DB_POSTGRESDB_USER | PostgreSQL user | (none) |
| DB_POSTGRESDB_PASSWORD | PostgreSQL password | (none) |
| EXECUTIONS_MODE | Execution mode (regular, queue) | regular |
| QUEUE_BULL_REDIS_HOST | Redis host (queue mode) | (none) |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 5678 | TCP | Web UI |

## Notes
- Data persists in `/home/node/.n8n` mount (SQLite DB, config, workflows, credentials).
- **WEBHOOK_URL is required** for webhook triggers to work.
- Use reverse proxy (nginx, Caddy, Traefik) with HTTPS for production.
- For queue mode (high load), run Redis and set `EXECUTIONS_MODE=queue`.
- Supports ARM64 and AMD64 architectures.
- Community nodes can be installed via npm in the container.