# manimbot

A simple **Discord bot** that can render [Manim](https://www.manim.community/) animations on demand.

## 🧩 What this repo contains

- `bot.py` — Discord bot entrypoint (uses `discord.py`)
- `render.py` — Helper that invokes `manim` to render a scene and returns the generated MP4
- `scenes.py` — Example Manim scene(s) that can be rendered by the bot
- `requirements.txt` — Python dependencies
- `.env.example` — Environment variable template

## 🚀 Getting started

1. **Install dependencies**

   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Create a Discord bot**

   1. Go to the Discord Developer Portal (https://discord.com/developers/applications)
   2. Create an application and add a bot user
   3. Copy the bot token

3. **Configure environment variables**

   ```bash
   cp .env.example .env
   # edit .env and set DISCORD_TOKEN
   ```

4. **Invite the bot to a server**

   Use the OAuth2 URL generator in the Developer Portal and grant the bot `Send Messages` and `Attach Files` permissions.

5. **Run the bot**

   ```bash
   python bot.py
   ```

## ▶️ Usage

In Discord, run:

- `!render HelloScene` — renders `HelloScene` from `scenes.py`
- `!render HelloScene h` — renders with high quality (`h`), or use `m` / `l`

The bot will reply with an MP4 attachment of the rendered animation.

## ✨ Add your own scenes

Edit `scenes.py` and add new `Scene` subclasses. Then call `!render YourSceneName`.
