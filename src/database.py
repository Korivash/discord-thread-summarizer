import psycopg2

class Database:
    def __init__(self, config):
        self.conn = psycopg2.connect(
            host=config.db_host,
            database=config.db_name,
            user=config.db_user,
            password=config.db_password
        )
        self.cursor = self.conn.cursor()
        self.initialize_database()

    def initialize_database(self):
        """
        Creates tables if they don't exist.
        """
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS discord_server (
                server_id INTEGER PRIMARY KEY,
                server_name VARCHAR,
                configuration JSON
            );
            CREATE TABLE IF NOT EXISTS discord_thread (
                thread_id INTEGER PRIMARY KEY,
                server_id INTEGER REFERENCES discord_server(server_id),
                last_summarized_at TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS summary (
                summary_id SERIAL PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                model_used VARCHAR,
                thread_id INTEGER REFERENCES discord_thread(thread_id),
                summary_text TEXT
            );
            CREATE TABLE IF NOT EXISTS \"user\" (
                user_id INTEGER PRIMARY KEY,
                preferences JSON
            );
        """)
        self.conn.commit()

    def save_summary(self, thread_id, model_used, summary_text):
        """
        Saves the summary to the database.
        """
        try:
            self.cursor.execute("""
                INSERT INTO summary (thread_id, model_used, summary_text)
                VALUES (%s, %s, %s)
            """, (thread_id, model_used, summary_text))
            self.conn.commit()
        except Exception as e:
            print(f"Error saving summary: {e}")
            self.conn.rollback()

    def close(self):
        """
        Closes the database connection.
        """
        self.cursor.close()
        self.conn.close()
