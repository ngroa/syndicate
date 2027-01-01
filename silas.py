import asyncio
import os
import random
import discord
from discord import app_commands
from discord.ext import commands

# ============ CONFIG — EDIT THESE ============
BOT_TOKEN = os.environ["DISCORD_TOKEN"]
ALLOWED_USER_ID = 810647692170231859          # Your Discord user ID (right-click your name → Copy User ID). Leave 0 for anyone.
MESSAGE_DELAY_MINUTES = 45.0  # Delay for /sabotage only (fractional OK, e.g. 0.5 = 30 sec)
AUTO_SKULL_USER_IDS = [810647692170231859, 1395754960548790282]
# =============================================

MESSAGES = [
    "Are you sure there are no spies in the server?",
    "My spies know how to do handle this server.",
    "Byers? Oh , just a little puppet of mine.",
    "Do you really think you’ve got a chance against me?",
    "Lucky for you , I cannot do anything else than talk.",
    "Your jokes aren’t funny at all.",
    "Investing in the server.. oh  , what a GREAT mistake.",
    "Look at that. My little target of a server.",
    "Welcome , to your doom.",
    "You’re all going to face my wrath soon.",
    "How funny it is for you to think that yall can stop me.",
    "There was never an option to keep the server alive.",
    "Maybe it’s time to check your server settings.",
    "Nice security you got here. But will it be enough to stop me?",
    "I would have gone for stronger security measures.",
    "I cannot accept defeat.",
    "You all think you’re the best at anything.",
    "Theo and Kaine… yet I thought you two were the most loyal.",
    "Does this server bring you back memories , or what?",
    "I’m not here to help you. I’m here to do the exact opposite.",
    "Feeling bad or sad? That’s cool.",
    "You’re such an idiot to run a command like that.",
    "Yall joking about me… but what if I actually am dangerous?",
    "Chair… don’t know much about him , but seems really stupid.",
    "Elina… how about that boyfriend of yours comes to confront me? Or…is he too scared?",
    "Shut the fuck up.",
    "Running commands like a brainless child.",
    "How did that sperm win…?",
    "Is this server a circus?",
    "I would better give back everything I ever flopped than participate in this server.",
    "My own alt account could be anywhere in this server.",
    "I’m always watching.",
    "You feel an evil presence nearby.",
    "Think this is funny? Just you wait a little longer…",
    "Want to see a magic trick?",
    "I can’t do much , except turn you against this server.",
    "“You’re mean”? No shit sherlock.",
    "You can’t win even an simple argument against me.",
    "I’m smarter than you think.",
    "I can see everything you type here…and it should be better for you to stop.",
    "I memorize everything you say about me.",
    "My presence means server death.",
    "Pike wishes for roles…? Not even in his dreams.",
    "Malik… another fool…",
    "Genuinely , what’s the purpose of this whole server?",
    "kenuineleyy more like SONIONELYY :joy:",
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

TERM_MESSAGES = [
    "why can't you shut up",
    "keep your opinions for yourself",
    "yeah i am talking to myself in 3am sharp, you got a problem?",
]

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


def is_allowed(interaction: discord.Interaction) -> bool:
    return not ALLOWED_USER_ID or interaction.user.id == ALLOWED_USER_ID


async def react_skull(message: discord.Message):
    try:
        await message.add_reaction("💀")
    except Exception:
        pass


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return
    if message.author.id in AUTO_SKULL_USER_IDS:
        await react_skull(message)


@bot.tree.command(name="sabotage", description="Post all sabotage messages randomly in this channel with a delay")
async def sabotage(interaction: discord.Interaction):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    shuffled = MESSAGES.copy()
    random.shuffle(shuffled)

    await interaction.response.send_message(
        f"Sabotaging this channel with {len(shuffled)} messages in random order "
        f"(one every {MESSAGE_DELAY_MINUTES} min)...",
        ephemeral=True,
    )

    for msg in shuffled:
        sent = await interaction.channel.send(msg)
        await react_skull(sent)
        await asyncio.sleep(MESSAGE_DELAY_MINUTES * 60)


@bot.tree.command(name="send", description="Post one random sabotage message instantly")
async def send(interaction: discord.Interaction):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    msg = random.choice(MESSAGES)
    sent = await interaction.channel.send(msg)
    await react_skull(sent)
    await interaction.response.send_message(f"Sent: {msg}", ephemeral=True)


@bot.tree.command(name="say", description="Make the bot say a custom message in this channel")
@app_commands.describe(message="The text to send")
async def say(interaction: discord.Interaction, message: str):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    await interaction.response.send_message("Sent.", ephemeral=True)
    sent = await interaction.channel.send(message)
    await react_skull(sent)


@bot.tree.command(name="t3rm", description="DM a user a random message")
@app_commands.describe(user="The user to DM")
async def t3rm(interaction: discord.Interaction, user: discord.User):
    if not is_allowed(interaction):
        await interaction.response.send_message("You can't use this.", ephemeral=True)
        return

    msg = random.choice(TERM_MESSAGES)
    try:
        dm = await user.send(msg)
        await react_skull(dm)
        await interaction.response.send_message(f"DM'd {user.mention}: {msg}", ephemeral=True)
    except discord.Forbidden:
        await interaction.response.send_message(
            f"Couldn't DM {user.mention} (their DMs are closed).", ephemeral=True
        )
    except Exception as e:
        await interaction.response.send_message(f"Failed to DM: {e}", ephemeral=True)


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


bot.run(BOT_TOKEN)
