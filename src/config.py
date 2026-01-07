import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    def __init__(self):
        self.discord_token = os.environ.get("DISCORD_TOKEN")
        self.openai_api_key = os.environ.get("OPENAI_API_KEY")
        self.db_host = os.environ.get("DB_HOST")
        self.db_name = os.environ.get("DB_NAME")
        self.db_user = os.environ.get("DB_USER")
        self.db_password = os.environ.get("DB_PASSWORD")
        self.redis_url = os.environ.get("REDIS_URL")
