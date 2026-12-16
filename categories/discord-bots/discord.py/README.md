# Discord.py Bot

Discord.py bot hosting egg with automatic dependency installation.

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
| `MAIN_FILE` | Main Python file (default: `main.py`) | ✅ Yes |
| `REQUIREMENTS_FILE` | Python requirements file (optional) | No |

## Features

- Auto-installs `discord.py` and `python-dotenv` if no requirements.txt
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