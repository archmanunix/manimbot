import os
import asyncio

from dotenv import load_dotenv
import discord
from discord.ext import commands

from render import render_scene

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise SystemExit("Missing DISCORD_TOKEN in environment")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (id={bot.user.id})")
    print("------")


@bot.command(name="render", help="Render a Manim scene. Usage: !render <SceneName> [quality]")
async def cmd_render(ctx, scene_name: str, quality: str = "m"):
    """Render a scene and send the resulting video file."""
    await ctx.send(f"Rendering **{scene_name}** (quality={quality}) ...")
    try:
        output_path = await asyncio.to_thread(render_scene, scene_name, quality=quality)
        await ctx.send(file=discord.File(output_path))
    except Exception as e:
        await ctx.send(f"❌ Render failed: {e}")


@bot.command(name="help", help="Show help for commands.")
async def cmd_help(ctx):
    embed = discord.Embed(title="manimbot commands", color=0x00FF00)
    embed.add_field(
        name="!render <SceneName> [quality]",
        value="Render a Manim scene and upload the MP4. Qualities: l/m/h",
        inline=False,
    )
    await ctx.send(embed=embed)


if __name__ == "__main__":
    bot.run(TOKEN)
