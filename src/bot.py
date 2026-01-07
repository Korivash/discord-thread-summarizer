import discord
from discord.ext import commands
from src.commands.summarize import Summarize

class DiscordBot(commands.Bot):
    def __init__(self, config, database):
        intents = discord.Intents.default()
        intents.message_content = True  # Required to read message content
        super().__init__(command_prefix=commands.when_mentioned_or("!"), intents=intents)
        self.config = config
        self.database = database

    async def on_ready(self):
        print(f'Logged in as {self.user.name} ({self.user.id})')
        await self.add_cog(Summarize(self, self.config, self.database))


