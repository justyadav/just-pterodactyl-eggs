# InfluxDB Time-Series Database Egg

Pterodactyl Panel egg for running InfluxDB time-series database (`influxdb:2.7`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- InfluxDB 2.7 time-series database
- Flux query language
- Built-in retention policies
- Persistent data and config storage

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure initial admin credentials and organization.
3. Access via assigned server IP and port 8086.
4. Web UI available at `http://<ip>:8086/`

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| DOCKER_INFLUXDB_INIT_MODE | Setup mode (setup/upgrade) | setup |
| DOCKER_INFLUXDB_INIT_USERNAME | Initial admin username | admin |
| DOCKER_INFLUXDB_INIT_PASSWORD | Initial admin password | changeme |
| DOCKER_INFLUXDB_INIT_ORG | Initial organization name | myorg |
| DOCKER_INFLUXDB_INIT_BUCKET | Initial bucket name | mybucket |
| DOCKER_INFLUXDB_INIT_ADMIN_TOKEN | Initial admin token (optional) | (auto-generated) |

## Notes
- Data persists in `/var/lib/influxdb2` and `/etc/influxdb2` mounts.
- Change default password before production use.
- Admin token is auto-generated if not provided.