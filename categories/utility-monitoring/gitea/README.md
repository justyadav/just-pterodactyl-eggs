# Gitea Egg

Pterodactyl Panel egg for running Gitea lightweight self-hosted Git service (`gitea/gitea:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Lightweight Git service (Go, ~50MB binary)
- GitHub-like interface (issues, PRs, wiki, releases)
- Git LFS support
- Webhooks and API
- OAuth2/OpenID Connect provider
- LDAP/Active Directory authentication
- Multiple databases (SQLite, MySQL, PostgreSQL, MSSQL, TiDB)
- Actions (CI/CD) support
- ARM64 and AMD64 support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `GITEA__server__DOMAIN` and `GITEA__server__ROOT_URL` (e.g., `https://git.example.com/`).
3. Set `GITEA__server__HTTP_PORT` (default 3000) and `GITEA__server__SSH_PORT` (default 22).
4. Generate `GITEA__security__SECRET_KEY`: `openssl rand -base64 32`.
5. For SQLite (default): no additional config needed.
6. For MySQL/PostgreSQL: set `GITEA__database__DB_TYPE`, `HOST`, `NAME`, `USER`, `PASSWD`.
7. Set `USER_UID`/`USER_GID` to match host user for file permissions.
8. Start server and access Web UI at `http://your-server:3000`.
9. Complete installation wizard on first visit.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| USER_UID | User UID | 1000 |
| USER_GID | User GID | 1000 |
| GITEA__database__DB_TYPE | Database type | sqlite3 |
| GITEA__database__HOST | Database host | (none) |
| GITEA__database__NAME | Database name | (none) |
| GITEA__database__USER | Database user | (none) |
| GITEA__database__PASSWD | Database password | (none) |
| GITEA__server__DOMAIN | Domain for instance | localhost |
| GITEA__server__SSH_PORT | SSH port | 22 |
| GITEA__server__HTTP_PORT | HTTP port | 3000 |
| GITEA__server__ROOT_URL | Root URL | (auto) |
| GITEA__security__INSTALL_LOCK | Lock installation | false |
| GITEA__security__SECRET_KEY | Secret key | (required) |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 3000 | TCP | Web UI |
| 22 | TCP | SSH Git |

## Notes
- Data persists in `/data` mount (repos, DB, attachments, avatars).
- Config persists in `/etc/gitea` mount.
- **SECRET_KEY is required** - generate with `openssl rand -base64 32`.
- Set `INSTALL_LOCK=true` after initial setup for security.
- Use reverse proxy (nginx, Caddy, Traefik) with HTTPS for production.
- SSH port 22 may conflict with host - consider using different port (e.g., 2222).
- For Actions (CI/CD), enable in config and run act_runner separately.
- Supports ARM64 and AMD64 architectures.