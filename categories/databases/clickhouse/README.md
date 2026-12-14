# ClickHouse Analytics Database Egg

Pterodactyl Panel egg for running ClickHouse column-oriented OLAP database (`clickhouse/clickhouse-server:24.4`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- ClickHouse 24.4 column-oriented database
- Ultra-fast analytical queries
- HTTP and native protocol interfaces
- Persistent data storage

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `CLICKHOUSE_PASSWORD` to a secure value.
3. Access via assigned server IP:
   - HTTP: port 8123
   - Native: port 9000

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| CLICKHOUSE_DB | Default database name | default |
| CLICKHOUSE_USER | Default user username | default |
| CLICKHOUSE_PASSWORD | Default user password | changeme |

## Notes
- Data persists in `/var/lib/clickhouse` mount.
- Change default password before production use.
- Optimized for analytical workloads (OLAP), not transactional (OLTP).