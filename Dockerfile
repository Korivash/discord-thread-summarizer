# Use a Python base image
FROM python:3.9-slim-buster

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Set environment variables (example - these should be passed in at runtime)
ENV DISCORD_BOT_TOKEN=your_discord_bot_token
ENV OPENAI_API_KEY=your_openai_api_key

# Command to run the bot
CMD ["python", "bot.py"]