# PostgreSQL Database Egg

Pterodactyl Panel egg for running PostgreSQL relational database (`postgres:16-alpine`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- PostgreSQL 16 relational database
- Full ACID compliance
- Persistent data storage
- Configurable superuser credentials

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `POSTGRES_PASSWORD` to a secure value.
3. Access via assigned server IP and port 5432.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| POSTGRES_DB | Default database name | postgres |
| POSTGRES_USER | Database superuser username | postgres |
| POSTGRES_PASSWORD | Database superuser password | changeme |

## Notes
- Data persists in `/var/lib/postgresql/data` mount.
- Change the default password before production use.