# SQLite Database Egg

Pterodactyl Panel egg for SQLite lightweight file-based database.

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Zero-configuration SQLite database
- File-based, no server process needed
- Persistent storage via mounted volume

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Database file created at `/data/database.sqlite` by default.
3. Access via `sqlite3` command or application code.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| DB_FILE | SQLite database file path | /data/database.sqlite |

## Notes
- No network ports exposed (file-based access only).
- Ideal for embedded applications, testing, and low-traffic apps.
- Data persists in `/data` mount.