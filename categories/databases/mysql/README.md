# MySQL Database Egg

Pterodactyl Panel egg for running MySQL relational database (`mysql:8.0`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- MySQL 8.0 relational database
- Persistent data storage
- Configurable root and user credentials

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `MYSQL_ROOT_PASSWORD` and `MYSQL_PASSWORD` to secure values.
3. Access via assigned server IP and port 3306.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| MYSQL_DATABASE | Default database name | mysql |
| MYSQL_USER | Default user username | user |
| MYSQL_PASSWORD | Default user password | changeme |
| MYSQL_ROOT_PASSWORD | Root user password | changeme |

## Notes
- Data persists in `/var/lib/mysql` mount.
- Change default passwords before production use.