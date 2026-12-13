# CouchDB Database Egg

Pterodactyl Panel egg for running Apache CouchDB document database (`couchdb:3.4`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- CouchDB 3.4 document database
- HTTP/REST API
- Multi-master replication
- Persistent data storage

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Set `COUCHDB_PASSWORD` to a secure value.
3. Access via assigned server IP and port 5984.
4. Admin UI available at `http://<ip>:5984/_utils/`

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| COUCHDB_USER | Admin username | admin |
| COUCHDB_PASSWORD | Admin password | changeme |

## Notes
- Data persists in `/opt/couchdb/data` mount.
- Change default password before production use.
- Supports CouchDB replication and clustering.