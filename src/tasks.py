from celery import Celery
from src.config import Config
from src.llm_handler import LLMHandler
from src.database import Database
import discord

config = Config()

celery_app = Celery('tasks', broker=config.redis_url)

@celery_app.task
def summarize_thread(thread_id):
    """
    Celery task to summarize a Discord thread.
    """
    # Initialize Discord bot (minimal initialization for fetching messages)
    intents = discord.Intents.default()
    intents.message_content = True
    bot = discord.Client(intents=intents)

    @bot.event
    async def on_ready():
        try:
            # Fetch thread messages
            channel = bot.get_channel(thread_id)
            messages = []
            async for message in channel.history(limit=None):
                messages.append(message.content)
            messages.reverse()  # Ensure chronological order
            thread_text = "\n".join(messages)

            # Summarize the thread
            llm_handler = LLMHandler(config)
            summary = llm_handler.summarize_text(thread_text)

            # Save the summary to the database
            db = Database(config)
            db.save_summary(thread_id, "text-davinci-003", summary)
            db.close()

            # Post the summary to the Discord thread
            channel = bot.get_channel(thread_id) # Get channel again to send message
            await channel.send(f"**Thread Summary:**\n{summary}")
        except Exception as e:
            print(f"Error during summarization task: {e}")
        finally:
            await bot.close() # Close the bot connection after summarization

    bot.run(config.discord_token) # Run the bot (briefly) within the task
