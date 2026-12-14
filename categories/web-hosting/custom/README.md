# Custom Web Environment Egg

Pterodactyl Panel egg for running custom web applications.

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Features
- Highly customizable environment
- Minimalist footprint (`alpine:latest`)

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Define custom startup command in variables.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| STARTUP_COMMAND | Custom startup command | echo 'Custom app started' |