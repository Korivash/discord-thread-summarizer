# Discord Thread Summarizer

> **Status: early prototype.** This repo is an experimental scaffold (it mixes Node.js and Python entry points and has not been tested end to end). It is not maintained or production-ready; treat it as a starting point. Issues and pull requests are welcome.

A Discord bot that automatically summarizes long threads using the OpenAI GPT API.

## Setup

1.  **Create a Discord bot** and obtain its token from the Discord Developer Portal.
2.  **Obtain an OpenAI API key** from the OpenAI website.
3.  **Set up a PostgreSQL database**.
4.  **Set up a Redis server**.
5.  **Clone this repository**.
6.  **Install dependencies:** `pip install -r requirements.txt`
7.  **Create a `.env` file** in the project root and populate it with the following variables:

    ```
    DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN
    OPENAI_API_KEY=YOUR_OPENAI_API_KEY
    DATABASE_URL=postgresql://user:password@host:port/database
    REDIS_URL=redis://localhost:6379/0
    ```

8.  **Run the bot:** `python src/index.py`

## Usage

1.  Invite the bot to your Discord server.
2.  In a Discord thread, use the `/summarize` command to trigger the bot.
3.  The bot will post a summary of the thread in the same thread.

## Configuration

-   **OpenAI model:** You can change the OpenAI model used for summarization in `src/summary_task.py`.
-   **Summary length:** You can adjust the `max_tokens` parameter in `src/summary_task.py` to control the length of the summary.

## Dependencies

-   discord.py
-   openai
-   psycopg2-binary
-   SQLAlchemy
-   python-dotenv
-   celery
-   redis
