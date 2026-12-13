# MariaDB Database Egg

Pterodactyl Panel egg for running MariaDB relational database (`mariadb:11.4`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- MariaDB 11.4 relational database (MySQL-compatible)
- Persistent data storage
- Configurable root and user credentials

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `MARIADB_ROOT_PASSWORD` and `MARIADB_PASSWORD` to secure values.
3. Access via assigned server IP and port 3306.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| MARIADB_DATABASE | Default database name | mariadb |
| MARIADB_USER | Default user username | user |
| MARIADB_PASSWORD | Default user password | changeme |
| MARIADB_ROOT_PASSWORD | Root user password | changeme |

## Notes
- Data persists in `/var/lib/mysql` mount.
- Change default passwords before production use.
- Drop-in replacement for MySQL in most cases.