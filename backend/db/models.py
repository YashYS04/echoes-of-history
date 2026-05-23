from sqlalchemy import Column, Integer, String, Text, Float, JSON, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
from uuid import uuid4

Base = declarative_base()

def new_id():
    return str(uuid4())

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=new_id)
    email = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Profile(Base):
    __tablename__ = "profiles"
    id = Column(String, primary_key=True, default=new_id)
    user_id = Column(String, ForeignKey("users.id"))
    display_name = Column(String)
    avatar_url = Column(String)

class World(Base):
    __tablename__ = "worlds"
    id = Column(String, primary_key=True, default=new_id)
    name = Column(String, nullable=False)
    description = Column(Text)
    era = Column(String)
    template_data = Column(JSON)

class WorldInstance(Base):
    __tablename__ = "world_instances"
    id = Column(String, primary_key=True, default=new_id)
    world_id = Column(String, ForeignKey("worlds.id"))
    user_id = Column(String, ForeignKey("users.id"))
    state = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_active = Column(DateTime, default=datetime.utcnow)

class Character(Base):
    __tablename__ = "characters"
    id = Column(String, primary_key=True, default=new_id)
    world_id = Column(String, ForeignKey("worlds.id"))
    name = Column(String, nullable=False)
    biography = Column(Text)
    ideology = Column(Text)
    goals = Column(Text)
    secrets = Column(Text)

class CharacterInstance(Base):
    __tablename__ = "character_instances"
    id = Column(String, primary_key=True, default=new_id)
    character_id = Column(String, ForeignKey("characters.id"))
    world_instance_id = Column(String, ForeignKey("world_instances.id"))
    state = Column(JSON)  # emotional_state, relationships, etc.

class Conversation(Base):
    __tablename__ = "conversations"
    id = Column(String, primary_key=True, default=new_id)
    world_instance_id = Column(String, ForeignKey("world_instances.id"))
    title = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Message(Base):
    __tablename__ = "messages"
    id = Column(String, primary_key=True, default=new_id)
    conversation_id = Column(String, ForeignKey("conversations.id"))
    sender_type = Column(String)  # user, character, system
    sender_id = Column(String)
    content = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Memory(Base):
    __tablename__ = "memories"
    id = Column(String, primary_key=True, default=new_id)
    world_instance_id = Column(String, ForeignKey("world_instances.id"))
    type = Column(String)  # episodic, semantic
    content = Column(Text)
    embedding = Column(JSON)  # pgvector
    importance = Column(Float, default=0.5)
    created_at = Column(DateTime, default=datetime.utcnow)

class Timeline(Base):
    __tablename__ = "timelines"
    id = Column(String, primary_key=True, default=new_id)
    world_instance_id = Column(String, ForeignKey("world_instances.id"))
    name = Column(String)
    is_canonical = Column(Integer, default=0)

class Branch(Base):
    __tablename__ = "branches"
    id = Column(String, primary_key=True, default=new_id)
    timeline_id = Column(String, ForeignKey("timelines.id"))
    parent_branch_id = Column(String, ForeignKey("branches.id"))
    name = Column(String)
    divergence_point = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

class Checkpoint(Base):
    __tablename__ = "checkpoints"
    id = Column(String, primary_key=True, default=new_id)
    branch_id = Column(String, ForeignKey("branches.id"))
    world_state = Column(JSON)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Event(Base):
    __tablename__ = "events"
    id = Column(String, primary_key=True, default=new_id)
    world_instance_id = Column(String, ForeignKey("world_instances.id"))
    type = Column(String)  # scheduled, triggered
    description = Column(Text)
    state_changes = Column(JSON)
    triggered_at = Column(DateTime)

class StateDiff(Base):
    __tablename__ = "state_diffs"
    id = Column(String, primary_key=True, default=new_id)
    event_id = Column(String, ForeignKey("events.id"))
    before_state = Column(JSON)
    after_state = Column(JSON)
    applied_at = Column(DateTime, default=datetime.utcnow)

class Source(Base):
    __tablename__ = "sources"
    id = Column(String, primary_key=True, default=new_id)
    title = Column(String)
    content = Column(Text)
    source_metadata = Column("metadata", JSON)

class Chunk(Base):
    __tablename__ = "chunks"
    id = Column(String, primary_key=True, default=new_id)
    source_id = Column(String, ForeignKey("sources.id"))
    content = Column(Text)
    embedding = Column(JSON)  # pgvector
    chunk_index = Column(Integer)
