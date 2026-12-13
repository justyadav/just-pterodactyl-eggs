# Elasticsearch Search Engine Egg

Pterodactyl Panel egg for running Elasticsearch search and analytics engine (`docker.elastic.co/elasticsearch/elasticsearch:8.13.0`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Elasticsearch 8.13 distributed search engine
- Single-node mode for development
- Optional security (x-pack) support
- Persistent data storage

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. For production, enable `xpack.security.enabled: true`.
3. Access via assigned server IP and port 9200 (HTTP) / 9300 (Transport).

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| discovery.type | Discovery type (single-node for dev) | single-node |
| xpack.security.enabled | Enable security features | false |
| ES_JAVA_OPTS | JVM heap options | -Xms512m -Xmx512m |

## Notes
- Data persists in `/usr/share/elasticsearch/data` mount.
- For production clusters, configure discovery and security properly.
- Requires adequate memory (default 512m heap).