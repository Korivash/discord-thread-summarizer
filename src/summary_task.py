# src/summary_task.py
from celery import Celery
import os
import openai
import discord
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv('REDIS_URL')
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

celery = Celery('summary_task', broker=REDIS_URL, backend=REDIS_URL)

openai.api_key = OPENAI_API_KEY

@celery.task
def summarize_thread(thread_id, thread_name):
    # Initialize Discord client within the task
    intents = discord.Intents.default()
    intents.messages = True
    intents.guilds = True
    bot = discord.Client(intents=intents)

    @bot.event
    async def on_ready():
        print(f'Summarizer bot logged in as {bot.user.name}')
        channel = bot.get_channel(int(thread_id))
        if channel:
            messages = []
            async for message in channel.history(limit=None):
                messages.append(message)

            messages.reverse()
            content = '\n'.join([f'{m.author.name}: {m.content}' for m in messages])

            # Call OpenAI API to summarize the content
            summary = summarize_content(content, thread_name)

            await channel.send(f'**Thread Summary:**\n{summary}')

        await bot.close()

    bot.run(DISCORD_TOKEN)

def summarize_content(content, thread_name):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=f"Summarize the following Discord thread content from {thread_name}:\n\n{content}\n\nSummary:",
            max_tokens=1024,
            n=1,
            stop=None,
            temperature=0.5,
        )
        return response.choices[0].text.strip()
    except Exception as e:
        return f"Error during summarization: {e}"
