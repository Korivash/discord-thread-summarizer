from celery import Celery
import os
from src.llm.llm_api import LLM
from src.database.database import Database
from src.utils.config import Config
from dotenv import load_dotenv

load_dotenv()

config = Config()
celery = Celery('tasks', broker=config.redis_url)
celery.config_from_object('celeryconfig')


@celery.task
def generate_summary(thread_id, server_id):
    llm = LLM(config.openai_api_key)
    database = Database(config.database_url)
    messages = get_thread_messages(thread_id)
    summary = llm.summarize_text(messages)
    save_summary(thread_id, server_id, summary)
    post_summary_to_discord(thread_id, summary)


def get_thread_messages(thread_id):
    # TODO: Implement fetching messages from Discord API
    # This is a placeholder
    return "This is a long thread. It has a lot of messages."


def save_summary(thread_id, server_id, summary):
    # TODO: Implement saving summary to the database
    print(f"Saving summary: {summary}")


def post_summary_to_discord(thread_id, summary):
    # TODO: Implement posting summary to Discord
    print(f"Posting summary to Discord: {summary}")
