import asyncio
import random
import discord
from discord import app_commands
from discord.ext import commands

# ============ CONFIG — EDIT THESE ============
import os
BOT_TOKEN = os.environ["DISCORD_TOKEN"]
ALLOWED_USER_ID = 810647692170231859          # Your Discord user ID (right-click your name → Copy User ID). Leave 0 for anyone.
CHANNEL_ID = 1586871870052114520               # Hardcode a channel ID, or leave 0 to pick via command
MESSAGE_DELAY_MINUTES = 30.0  # Delay for /sabotage only (fractional OK, e.g. 0.5 = 30 sec)
# =============================================

MESSAGES = [
    "Dgs actions will bring everyone down.",
    "There’s no point for you to believe in EFS anymore.",
    "Sabotage. Sabotage! SABOTAGE!",
    "Why are you a part of this?",
    "You’re a failure. Genuinely.",
    "You all betrayed me. Soon , you’ll face my wrath.",
    "Stop , and leave the server.",
    "You wish to know your own fate , or the servers?",
    "Hope is nothing but a cheap trick of the mind.",
    "You’ll all end up in a bad place.",
    "Stop trying.",
    "Are you really this desperate?",
    "You just had to turn against me.",
    "Just you wait.",
    "It cannot be repaired anymore.",
    "Nothing for me to tell you , idiot.",
    "Proing is as weak as a clueless flop victim.",
    "Jamy is nothing but a clown.",
    "Dgs a complete buffon.",
    "Chair , Capy , Raul are nothing but morons.",
    "I’m happy I took my revenge.",
    "Nei deserved it.",
    "Destruction was the only answer.",
    "In my opinion , this server sucks.",
    "Wish for the real Silas to show up?",
    "Fuck you.",
    "...",
    "Failures over failures…",
]

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


def resolve_channel(channel):
    """Return the target channel: hardcoded CHANNEL_ID wins, else the passed channel."""
    if CHANNEL_ID:
        return bot.get_channel(CHANNEL_ID)
    return channel


def is_allowed(interaction: discord.Interaction) -> bool:
    return not ALLOWED_USER_ID or interaction.user.id == ALLOWED_USER_ID


@bot.tree.command(name="sabotage", description="Post the sabotage messages into a channel with a delay")
@app_commands.describe(channel="The channel to post into (optional if hardcoded)")
async def sabotage(interaction: discord.Interaction, channel: discord.TextChannel = None):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    target = resolve_channel(channel)
    if target is None:
        await interaction.response.send_message(
            "No channel found. Set CHANNEL_ID or pass a channel.", ephemeral=True
        )
        return

    await interaction.response.send_message(
        f"Sabotaging {target.mention} with {len(MESSAGES)} messages "
        f"(one every {MESSAGE_DELAY_MINUTES} min)...",
        ephemeral=True,
    )

    for msg in MESSAGES:
        await target.send(msg)
        await asyncio.sleep(MESSAGE_DELAY_MINUTES * 60)


@bot.tree.command(name="send", description="Post one random sabotage message instantly")
@app_commands.describe(channel="The channel to post into (optional if hardcoded)")
async def send(interaction: discord.Interaction, channel: discord.TextChannel = None):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    target = resolve_channel(channel)
    if target is None:
        await interaction.response.send_message(
            "No channel found. Set CHANNEL_ID or pass a channel.", ephemeral=True
        )
        return

    msg = random.choice(MESSAGES)
    await target.send(msg)
    await interaction.response.send_message(f"Sent to {target.mention}: {msg}", ephemeral=True)


@bot.tree.command(name="say", description="Make the bot say a custom message")
@app_commands.describe(
    message="The text to send",
    channel="The channel to post into (optional if hardcoded)",
)
async def say(interaction: discord.Interaction, message: str, channel: discord.TextChannel = None):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    target = resolve_channel(channel)
    if target is None:
        await interaction.response.send_message(
            "No channel found. Set CHANNEL_ID or pass a channel.", ephemeral=True
        )
        return

    await interaction.response.send_message(f"Sent to {target.mention}.", ephemeral=True)
    await target.send(message)


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


bot.run(BOT_TOKEN)