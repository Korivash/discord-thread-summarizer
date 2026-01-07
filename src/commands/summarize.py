import discord
from discord.ext import commands
from src.tasks.summarization_task import generate_summary

class Summarize(commands.Cog):
    def __init__(self, bot, config, database):
        self.bot = bot
        self.config = config
        self.database = database

    @commands.command(name="summarize")
    async def summarize(self, ctx):
        await ctx.send("Summarizing thread...")
        thread_id = ctx.channel.id
        server_id = ctx.guild.id
        generate_summary.delay(thread_id, server_id)
        await ctx.send("Summary generation started.  I'll post the summary when it's ready.")


