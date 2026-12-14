# PHP Web Server Egg

Pterodactyl Panel egg for running PHP applications with PHP-FPM (`php:8.3-fpm-alpine`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Lightweight PHP-FPM container (`php:8.3-fpm-alpine`)
- Ready for Laravel, Symfony, WordPress, and custom PHP apps
- Configurable document root
- Configurable PHP settings (memory limit, execution time)

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Place PHP application files into the web directory (`public/` by default).
3. Access via assigned server IP and port (PHP-FPM runs on port 9000).

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| DOCUMENT_ROOT | Web root directory inside container | public |
| PHP_MEMORY_LIMIT | Maximum memory PHP can use | 256M |
| PHP_MAX_EXECUTION_TIME | Maximum script execution time in seconds | 30 |