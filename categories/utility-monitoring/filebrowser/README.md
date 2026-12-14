# File Browser Egg

Pterodactyl Panel egg for running File Browser web-based file manager (`filebrowser/filebrowser:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Clean, responsive web UI
- File upload/download/delete/rename/move/copy
- Multiple users with permissions
- Archive extraction (zip, tar, gz, etc.)
- Image/video/audio preview
- Text editor with syntax highlighting
- Shell/terminal access (optional)
- Search and sort
- Dark/light theme
- Single binary, no dependencies

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Configure `FB_ROOT` (default `/srv`) - mount the directory you want to manage.
3. Set `FB_PORT` (default 8080) and `FB_ADDRESS`.
4. Set `FB_BASE_URL` if running behind reverse proxy subpath (e.g., `/files`).
5. Default auth: username `admin`, password `admin` (change on first login!).
6. Disable auth with `FB_NO_AUTH=true` (not recommended for production).
7. Start server and access Web UI at `http://your-server:8080`.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| FB_DATABASE | Database path | /database/filebrowser.db |
| FB_ROOT | Root directory to serve | /srv |
| FB_ADDRESS | Bind address | 0.0.0.0 |
| FB_PORT | HTTP port | 8080 |
| FB_BASE_URL | Base URL (subpath) | (none) |
| FB_LOG | Log output | stdout |
| FB_NO_AUTH | Disable authentication | false |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| 8080 | TCP | Web UI |

## Notes
- Files to manage persist in `/srv` mount.
- Database persists in `/database` mount.
- **Change default admin/admin credentials immediately!**
- Auto-creates admin user on first run if database doesn't exist.
- Use reverse proxy (nginx, Caddy, Traefik) with HTTPS for production.
- Mount any host directory to `/srv` to manage those files.
- Supports ARM64 and AMD64 architectures.
- Lightweight alternative to Nextcloud/ownCloud for simple file management.