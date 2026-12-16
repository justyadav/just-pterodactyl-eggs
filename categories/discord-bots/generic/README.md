# Generic Discord Bot

Multi-language generic Discord bot hosting egg supporting Python and Node.js.

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yaduvanshi1816_](https://instagram.com/yaduvanshi1816_)
Discord: `yaduvanshi1816_`

## Required Configuration

Set these variables in **Startup → Variables** before starting:

| Variable | Description | Required |
|----------|-------------|----------|
| `BOT_TOKEN` | Discord Bot Token from Developer Portal | ✅ Yes |
| `APPLICATION_ID` | Discord Application ID (for slash commands) | ✅ Yes |
| `MAIN_FILE` | Main file (Python: `main.py`, Node.js: `index.js`) | ✅ Yes |

## Features

- Auto-detects Python (requirements.txt) or Node.js (package.json)
- Auto-installs dependencies for both languages
- Generates starter bot template on first run
- Supports slash commands via `APPLICATION_ID`
- Ready detection: "Bot is ready!"

## Links

- **Website:** https://enderbot.bond
- **Discord:** yaduvanshi1816_
- **Instagram:** yaduvanshi1816_
- **Repository:** https://github.com/justyadav/just-pterodactyl-eggs

## License

MIT