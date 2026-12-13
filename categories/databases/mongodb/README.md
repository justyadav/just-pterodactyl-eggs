# MongoDB Database Egg

Pterodactyl Panel egg for running MongoDB NoSQL database (`mongo:7.0`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- MongoDB 7.0 NoSQL database
- Persistent data storage
- Default database creation support

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure environment variables if needed.
3. Access via assigned server IP and port 27017.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| MONGO_INITDB_DATABASE | Default database to create | admin |

## Notes
- Data persists in `/data/db` mount.
- For authentication, configure via MongoDB initialization scripts.