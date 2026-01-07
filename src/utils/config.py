import os

class Config:
    def __init__(self):
        self.discord_token = os.getenv("DISCORD_TOKEN")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.database_url = os.getenv("DATABASE_URL")
        self.redis_url = os.getenv("REDIS_URL")
