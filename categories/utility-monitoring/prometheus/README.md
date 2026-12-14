# Prometheus Egg

Pterodactyl Panel egg for running Prometheus monitoring and alerting toolkit (`prom/prometheus:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Multi-dimensional data model with time series data
- PromQL query language
- Pull-based metrics collection
- Service discovery (static, DNS, Consul, Kubernetes, etc.)
- Alerting with Alertmanager
- Horizontal federation
- TSDB storage with compression

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `PORT` (default 9090).
3. Set `RETENTION_TIME` (e.g., 15d, 30d, 90d) and optionally `RETENTION_SIZE`.
4. Mount your `prometheus.yml` config to `/etc/prometheus`.
5. Start server and access Web UI at `http://your-server:9090`.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| PORT | HTTP port | 9090 |
| RETENTION_TIME | Data retention time | 15d |
| RETENTION_SIZE | Data retention size | (none) |
| ENABLE_ADMIN_API | Enable admin API | true |
| ENABLE_LIFECYCLE | Enable lifecycle API | true |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 9090 | TCP | Web UI & API |

## Notes
- Data persists in `/prometheus` mount (TSDB).
- Config persists in `/etc/prometheus` mount.
- You MUST provide a `prometheus.yml` config file in the config mount.
- Example minimal config:
```yaml
global:
  scrape_interval: 15s
scrape_configs:
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
```
- Works with Grafana as data source.
- Pair with Alertmanager for alerting.
- Supports ARM64 and AMD64 architectures.