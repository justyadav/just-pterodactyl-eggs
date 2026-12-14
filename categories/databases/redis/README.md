# Redis In-Memory Store Egg

Pterodactyl Panel egg for running Redis in-memory data store (`redis:7-alpine`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Redis 7 in-memory data store
- Optional password authentication
- Persistent data storage (AOF/RDB)
- Pub/Sub, caching, session storage

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Optionally set `REDIS_PASSWORD` for authentication.
3. Access via assigned server IP and port 6379.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| REDIS_PASSWORD | Redis password (optional) | (empty) |

## Notes
- Data persists in `/data` mount.
- Supports Redis persistence (AOF/RDB).
- For production, always set a strong password.