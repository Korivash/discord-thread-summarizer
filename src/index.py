# src/index.py
import discord
import os
from discord.ext import commands
from dotenv import load_dotenv
from src.summary_task import summarize_thread

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.messages = True
intents.guilds = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user.name} has connected to Discord!')

@bot.command(name='summarize', help='Summarizes the current thread.')
async def summarize(ctx):
    thread = ctx.channel
    if not isinstance(thread, discord.Thread):
        await ctx.send('This command can only be used in a thread.')
        return
    
    await ctx.send('Summarizing the thread... please wait.')
    task = summarize_thread.delay(thread.id, thread.name)
    # You can fetch the result later using task.get()

bot.run(TOKEN)
