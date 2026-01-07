from sqlalchemy import create_engine, Column, Integer, String, DateTime, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True)
    preferences = Column(JSON)

class Summary(Base):
    __tablename__ = "summaries"
    summary_id = Column(Integer, primary_key=True)
    created_at = Column(DateTime)
    model_used = Column(String)
    thread_id = Column(Integer, ForeignKey("discord_threads.thread_id"))
    summary_text = Column(Text)

    discord_thread = relationship("DiscordThread", back_populates="summaries")

class DiscordThread(Base):
    __tablename__ = "discord_threads"
    server_id = Column(Integer, ForeignKey("discord_servers.server_id"))
    last_summarized_at = Column(DateTime)
    thread_id = Column(Integer, primary_key=True)

    discord_server = relationship("DiscordServer", back_populates="discord_threads")
    summaries = relationship("Summary", back_populates="discord_thread")

class DiscordServer(Base):
    __tablename__ = "discord_servers"
    server_name = Column(String)
    configuration = Column(JSON)
    server_id = Column(Integer, primary_key=True)

    discord_threads = relationship("DiscordThread", back_populates="discord_server")

