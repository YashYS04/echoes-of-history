# Echoes of History Architecture

## Overview

Echoes of History is a living historical simulation platform. Users do not talk to a single assistant; they enter a world instance where actions move factions, relationships, event queues, memories, and branch timelines.

```mermaid
graph TB
    U[User] --> FE[Next.js 15 UI]
    FE --> REST[FastAPI REST]
    FE --> WS[FastAPI WebSocket]
    REST --> DB[(Supabase Postgres)]
    WS --> SG[LangGraph Simulation Graph]
    SG --> MEM[Hybrid Memory Retrieval]
    SG --> RAG[Historical RAG]
    SG --> GEMMA[Gemma 4 31B Dense]
    SG --> TIMELINE[Timeline Engine]
    SG --> DB
    RAG --> VEC[(pgvector or Chroma)]
```

## Simulation Loop

```mermaid
sequenceDiagram
    participant UI as Client
    participant WS as WebSocket
    participant G as LangGraph
    participant R as RAG + Memory
    participant M as Gemma 4
    participant T as Timeline Engine
    UI->>WS: user_action + current state
    WS->>G: invoke simulation state
    G->>R: retrieve sources and memories
    G->>M: simulate world tick
    G->>T: branch/checkpoint if divergence
    G->>M: character dialogue + narration
    G-->>WS: narration, dialogue, state patch, sources
    WS-->>UI: realtime event stream
```

## Backend Packages

- `ai/`: Gemma adapters, prompts, safety and uncertainty policy.
- `orchestration/`: LangGraph graphs for simulation, debate, and alternate history.
- `simulation/`: world state manager, event simulator, timeline engine, character manager.
- `memory/`: summaries, retrieval, local index abstraction.
- `rag/`: ingestion, retrieval, citation formatting.
- `api/`: REST and WebSocket contracts.
- `db/`: SQLAlchemy models aligned with Supabase migrations.

## Historical Integrity

Outputs separate canonical history from simulated branch consequences. Factual claims prefer retrieved source snippets. If no retrieved source supports a claim, the UI and safety policy can mark it as simulated interpretation.
