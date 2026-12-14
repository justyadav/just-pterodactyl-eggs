# Vaultwarden Egg

Pterodactyl Panel egg for running Vaultwarden (Bitwarden-compatible password manager) (`vaultwarden/server:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Bitwarden-compatible API (works with official Bitwarden clients)
- Password manager with zero-knowledge encryption
- Two-factor authentication (TOTP, Duo, YubiKey, WebAuthn)
- Password sharing (organizations, collections)
- Secure notes and card storage
- Data breach monitoring (Have I Been Pwned)
- Self-hosted, lightweight (Rust), low resource usage
- SQLite, MySQL, PostgreSQL support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `DOMAIN` (required for WebSocket, email, etc.) - e.g., `https://vault.example.com`.
3. Set `SIGNUPS_ALLOWED` and `INVITATIONS_ALLOWED` as needed.
4. Generate `ADMIN_TOKEN`: `openssl rand -base64 48` (required for admin panel).
5. For SQLite (default): no additional config needed.
6. For MySQL/PostgreSQL: set `DATABASE_URL` (e.g., `mysql://user:pass@host/db`).
6. Start server and access Web UI at `http://your-server:8000`.
7. Access admin panel at `https://vault.example.com/admin` with token.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| SIGNUPS_ALLOWED | Allow new user signups | true |
| INVITATIONS_ALLOWED | Allow invited users to register | true |
| DOMAIN | Domain for instance (required) | (none) |
| ROCKET_PORT | HTTP port | 8000 |
| ROCKET_ADDRESS | Bind address | 0.0.0.0 |
| DATABASE_URL | Database connection string | sqlite:///data/db.sqlite3 |
| ADMIN_TOKEN | Admin panel token | (required) |
| DISABLE_ADMIN_TOKEN | Disable admin panel | false |
| LOG_LEVEL | Log level | info |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 8000 | TCP | Web UI & API |

## Notes
- Data persists in `/data` mount (SQLite DB, attachments, sends).
- **DOMAIN is required** for WebSocket notifications, email links, and U2F/WebAuthn.
- Use reverse proxy (nginx, Caddy, Traefik) with HTTPS for production.
- Generate ADMIN_TOKEN: `openssl rand -base64 48`.
- Admin panel at `/admin` with token for user management, logs, etc.
- SMTP config via additional env vars (SMTP_HOST, SMTP_FROM, etc.) - see docs.
- Supports ARM64 and AMD64 architectures.
- Works with all official Bitwarden clients (Web, Desktop, Mobile, Browser extensions, CLI).