# MinIO Egg

Pterodactyl Panel egg for running MinIO high-performance S3-compatible object storage (`minio/minio:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- S3 API compatible (works with AWS SDK, boto3, s3cmd, etc.)
- High performance (read/write > 100 Gbps)
- Erasure coding & bitrot protection
- Multi-tenancy with IAM policies
- Bucket notifications (Kafka, NATS, Webhooks, etc.)
- Built-in web console
- Replication (site, bucket, object)
- Lambda compute (serverless functions)
- Prometheus metrics

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `MINIO_ROOT_USER` and `MINIO_ROOT_PASSWORD` (change defaults!).
3. Set `MINIO_SERVER_URL` to your public URL (e.g., `https://minio.example.com`).
4. Configure `MINIO_API_PORT` (default 9000) and `MINIO_CONSOLE_PORT` (default 9001).
5. Set `MINIO_BROWSER=on` to enable web console.
6. Start server and access:
   - S3 API: `http://your-server:9000`
   - Web Console: `http://your-server:9001`
7. Login with root user/password.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| MINIO_ROOT_USER | Root user (access key) | minioadmin |
| MINIO_ROOT_PASSWORD | Root password (secret key) | minioadmin |
| MINIO_SERVER_URL | Server URL | (none) |
| MINIO_BROWSER | Enable web console (on/off) | on |
| MINIO_API_PORT | API (S3) port | 9000 |
| MINIO_CONSOLE_PORT | Console port | 9001 |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 9000 | TCP | S3 API |
| 9001 | TCP | Web Console |

## Notes
- Data persists in `/data` mount (buckets, objects).
- Config persists in `/root/.minio` mount.
- **Change default credentials immediately!**
- Use reverse proxy (nginx, Caddy, Traefik) with HTTPS for production.
- Set `MINIO_SERVER_URL` for proper presigned URLs and console redirects.
- For distributed mode, run multiple MinIO nodes with same config (see docs).
- Supports ARM64 and AMD64 architectures.
- Works with any S3-compatible client (AWS CLI, s3cmd, MinIO Client, Cyberduck, etc.).