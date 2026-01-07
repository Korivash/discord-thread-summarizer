import discord
from discord.ext import commands
from src.llm_handler import LLMHandler
from src.database import Database
from src.tasks import summarize_thread

class DiscordBot(commands.Bot):
    def __init__(self, config):
        intents = discord.Intents.default()
        intents.message_content = True  # Enable message content intent
        super().__init__(command_prefix=commands.when_mentioned_or("!"), intents=intents)
        self.config = config
        self.llm_handler = LLMHandler(config)
        self.db = Database(config)

    async def on_ready(self):
        print(f'Logged in as {self.user.name}')
        print(f'Bot ID: {self.user.id}')

    @commands.command(name='summarize')
    async def summarize(self, ctx):
        """Summarizes the current thread."""
        thread_id = ctx.channel.id
        await ctx.send("Summarizing thread... please wait.")
        summarize_thread.delay(thread_id) # Asynchronous task

    async def on_message(self, message):
        # Process commands
        await self.process_commands(message)
