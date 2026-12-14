# React Static Site Egg

Pterodactyl Panel egg for hosting React single-page applications (SPA) using Nginx (`nginx:alpine`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Lightweight Nginx container (`nginx:alpine`)
- SPA routing support (falls back to index.html)
- Ready for `npm run build` output
- Configurable build output directory

## Usage
1. Build your React app: `npm run build` (outputs to `build/` by default)
2. Import `egg.json` into Pterodactyl Panel.
3. Upload build output to the web directory.
4. Access via assigned server IP and port.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| DOCUMENT_ROOT | Build output directory | build |

## Notes
- This egg serves static files only. For SSR, use the Next.js egg.
- Ensure your React app is built for production before deploying.