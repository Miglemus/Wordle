import discord
from discord import app_commands
import os
from dotenv import load_dotenv


class WordleBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = WordleBot()

@bot.event
async def on_ready():
    print(f'🤖 Successfully logged in as {bot.user}!')

# Setting up a simple slash command
@bot.tree.command(name="ping", description="Test if the bot is responsive")
async def ping(interaction: discord.Interaction):
    # 'ephemeral=True' means only the user running the command can see the response
    await interaction.response.send_message("Pong! I am awake.", ephemeral=True)

load_dotenv()  # Load environment variables from .env file
token = os.getenv("DISCORD_TOKEN")
bot.run(token)
