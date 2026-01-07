# src/models.py
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

engine = create_engine(DATABASE_URL)
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    user_id = Column(Integer, primary_key=True)
    preferences = Column(JSON)

class Summary(Base):
    __tablename__ = 'summaries'

    summary_id = Column(Integer, primary_key=True)
    created_at = Column(DateTime)
    model_used = Column(String)
    thread_id = Column(Integer, ForeignKey('discord_threads.thread_id'))
    summary_text = Column(Text)

class DiscordThread(Base):
    __tablename__ = 'discord_threads'

    server_id = Column(Integer, ForeignKey('discord_servers.server_id'))
    last_summarized_at = Column(DateTime)
    thread_id = Column(Integer, primary_key=True)

class DiscordServer(Base):
    __tablename__ = 'discord_servers'

    server_name = Column(String)
    configuration = Column(JSON)
    server_id = Column(Integer, primary_key=True)

Base.metadata.create_all(engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
