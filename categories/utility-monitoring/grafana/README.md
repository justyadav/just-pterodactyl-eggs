# Grafana Egg

Pterodactyl Panel egg for running Grafana analytics & monitoring visualization platform (`grafana/grafana:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Beautiful dashboards and visualizations
- Supports 30+ data sources (Prometheus, InfluxDB, Loki, MySQL, PostgreSQL, etc.)
- Alerting with multiple notification channels
- Plugin ecosystem
- Multi-tenancy and team support
- Provisioning as code (dashboards, datasources, plugins)

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `GF_SECURITY_ADMIN_USER` and `GF_SECURITY_ADMIN_PASSWORD` (change defaults!).
3. Set `GF_SERVER_HTTP_PORT` if needed (default 3000).
4. For SQLite (default): no additional config needed.
5. For MySQL/PostgreSQL: set `GF_DATABASE_TYPE`, `GF_DATABASE_HOST`, `GF_DATABASE_NAME`, `GF_DATABASE_USER`, `GF_DATABASE_PASSWORD`.
6. Add plugins via `GF_INSTALL_PLUGINS` (comma-separated).
7. Start server and access Web UI at `http://your-server:3000`.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| GF_SERVER_HTTP_PORT | HTTP port | 3000 |
| GF_SECURITY_ADMIN_USER | Admin username | admin |
| GF_SECURITY_ADMIN_PASSWORD | Admin password | admin |
| GF_INSTALL_PLUGINS | Plugins to install (comma-separated) | (none) |
| GF_DATABASE_TYPE | Database type (sqlite3, mysql, postgres) | sqlite3 |
| GF_DATABASE_HOST | Database host (MySQL/PostgreSQL) | (none) |
| GF_DATABASE_NAME | Database name (MySQL/PostgreSQL) | (none) |
| GF_DATABASE_USER | Database user (MySQL/PostgreSQL) | (none) |
| GF_DATABASE_PASSWORD | Database password (MySQL/PostgreSQL) | (none) |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 3000 | TCP | Web UI |

## Notes
- Data persists in `/var/lib/grafana` mount (SQLite DB, plugins, dashboards).
- Provisioning configs in `/etc/grafana/provisioning`.
- Default uses SQLite - no external database required.
- For production, consider MySQL/PostgreSQL for better performance.
- Change default admin password immediately!
- Works great with Prometheus (add as data source).
- Supports ARM64 and AMD64 architectures.