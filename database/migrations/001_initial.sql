-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Profiles table
CREATE TABLE IF NOT EXISTS profiles (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    user_id TEXT REFERENCES users(id) ON DELETE CASCADE,
    display_name VARCHAR(255),
    avatar_url TEXT
);

-- Worlds table
CREATE TABLE IF NOT EXISTS worlds (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    era VARCHAR(100),
    template_data JSONB
);

-- World instances table
CREATE TABLE IF NOT EXISTS world_instances (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    world_id TEXT REFERENCES worlds(id) ON DELETE CASCADE,
    user_id TEXT,
    state JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_active TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Characters table
CREATE TABLE IF NOT EXISTS characters (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    world_id TEXT REFERENCES worlds(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    biography TEXT,
    ideology TEXT,
    goals TEXT,
    secrets TEXT
);

-- Character instances table
CREATE TABLE IF NOT EXISTS character_instances (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    character_id TEXT REFERENCES characters(id) ON DELETE CASCADE,
    world_instance_id TEXT REFERENCES world_instances(id) ON DELETE CASCADE,
    state JSONB
);

-- Conversations table
CREATE TABLE IF NOT EXISTS conversations (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    world_instance_id TEXT REFERENCES world_instances(id) ON DELETE CASCADE,
    title VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Messages table
CREATE TABLE IF NOT EXISTS messages (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    conversation_id TEXT REFERENCES conversations(id) ON DELETE CASCADE,
    sender_type VARCHAR(50), -- user, character, system
    sender_id VARCHAR(255),
    content TEXT,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Memories table
CREATE TABLE IF NOT EXISTS memories (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    world_instance_id TEXT REFERENCES world_instances(id) ON DELETE CASCADE,
    type VARCHAR(50), -- episodic, semantic
    content TEXT,
    embedding vector(384), -- for sentence-transformers
    importance FLOAT DEFAULT 0.5,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Timelines table
CREATE TABLE IF NOT EXISTS timelines (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    world_instance_id TEXT REFERENCES world_instances(id) ON DELETE CASCADE,
    name VARCHAR(255),
    is_canonical BOOLEAN DEFAULT FALSE
);

-- Branches table
CREATE TABLE IF NOT EXISTS branches (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    timeline_id TEXT REFERENCES timelines(id) ON DELETE CASCADE,
    parent_branch_id TEXT REFERENCES branches(id) ON DELETE SET NULL,
    name VARCHAR(255),
    divergence_point JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Checkpoints table
CREATE TABLE IF NOT EXISTS checkpoints (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    branch_id TEXT REFERENCES branches(id) ON DELETE CASCADE,
    world_state JSONB,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Events table
CREATE TABLE IF NOT EXISTS events (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    world_instance_id TEXT REFERENCES world_instances(id) ON DELETE CASCADE,
    type VARCHAR(50), -- scheduled, triggered
    description TEXT,
    state_changes JSONB,
    triggered_at TIMESTAMP WITH TIME ZONE
);

-- State diffs table
CREATE TABLE IF NOT EXISTS state_diffs (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    event_id TEXT REFERENCES events(id) ON DELETE CASCADE,
    before_state JSONB,
    after_state JSONB,
    applied_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Sources table
CREATE TABLE IF NOT EXISTS sources (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    title VARCHAR(255),
    content TEXT,
    metadata JSONB
);

-- Chunks table
CREATE TABLE IF NOT EXISTS chunks (
    id TEXT PRIMARY KEY DEFAULT gen_random_uuid()::text,
    source_id TEXT REFERENCES sources(id) ON DELETE CASCADE,
    content TEXT,
    embedding vector(384),
    chunk_index INTEGER
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_world_instances_user_id ON world_instances(user_id);
CREATE INDEX IF NOT EXISTS idx_memories_world_instance ON memories(world_instance_id);
CREATE INDEX IF NOT EXISTS idx_chunks_source ON chunks(source_id);
CREATE INDEX IF NOT EXISTS idx_memories_embedding ON memories USING ivfflat (embedding vector_cosine_ops);
CREATE INDEX IF NOT EXISTS idx_chunks_embedding ON chunks USING ivfflat (embedding vector_cosine_ops);
