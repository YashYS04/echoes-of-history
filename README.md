# Echoes of History

**Tagline:** Step Into Living History.

Echoes of History is a full-stack AI historical world simulation platform. It is designed as a living simulation, not a chatbot: user actions alter faction power, unrest, relationships, events, long-term memory, and timeline branches.

## Architecture

```mermaid
graph TB
    A[Next.js 15 Frontend] --> B[FastAPI REST]
    A --> C[WebSocket Simulation Stream]
    C --> D[LangGraph Simulation Graph]
    D --> E[Gemma 4 31B Dense via Ollama/HF]
    D --> F[RAG + Memory Retrieval]
    D --> G[Timeline Engine]
    B --> H[(Supabase Postgres)]
    F --> I[(pgvector or Chroma)]
```

## Why Gemma 4

Gemma 4 31B Dense is the core reasoning engine for world ticks, branch reasoning, multi-character orchestration, character dialogue, cinematic narration, and contextual memory use. The backend uses a stateful orchestration loop:

`user action -> retrieve context -> simulate world tick -> update relationships/timeline -> generate multi-voice output -> persist/checkpoint -> stream to client`

## Implemented MVP

- Roman Senate, 44 BCE: Caesar, Brutus, Cassius, Antony, Cicero.
- Mughal Court, Akbar era: Akbar, Birbal, Abul Fazl, Raja Man Singh, conservative cleric.
- World state model: factions, resources, laws, unrest, alliances, event queue, locations.
- Timeline branching and checkpoint scaffolding.
- Debate arena with 5-round multi-character orchestration.
- Alternate-history lab with assumptions, divergences, stabilising forces, plausible end states, uncertainty notes.
- RAG/source panel and citation formatting.
- Saved simulations dashboard.
- Required pages: landing, world selection, simulation interface, timeline explorer, debate arena, alternate-history lab, user dashboard, saved simulations.

## Repo

- `frontend/`: Next.js 15, React, TypeScript, TailwindCSS, Framer Motion.
- `backend/`: FastAPI, LangGraph, WebSockets, Gemma/Ollama adapter, simulation packages.
- `database/`: Supabase migration and seed data.
- `docs/`: architecture, OpenAPI spec, WebSocket schema.
- `deployment/`: Docker, Railway, Vercel config.

## Setup

### Backend

```powershell
cd backend
..\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

Optional environment:

```env
DATABASE_URL=postgresql://...
SUPABASE_URL=...
SUPABASE_ANON_KEY=...
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma4:e2b
AI_PROVIDER=ollama
GOOGLE_AI_API_KEY=
GOOGLE_AI_MODEL=gemma-4-26b-a4b-it
```

Run Ollama when using live Gemma:

```powershell
ollama pull gemma4:e2b
ollama run gemma4:e2b
```

The local demo falls back gracefully when Postgres or Ollama are not configured.

To use a Google AI Studio API key instead of Ollama:

```env
AI_PROVIDER=google_ai
GOOGLE_AI_API_KEY=your_key_here
GOOGLE_AI_MODEL=gemma-4-26b-a4b-it
```

Use the exact model id shown in Google AI Studio or returned by the Gemini API models list.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Set `NEXT_PUBLIC_API_URL=http://localhost:8000` if using a non-default backend port.

## Verification

```powershell
python -m compileall backend
cd frontend
npm.cmd run build
```

## Deployment

- Frontend: deploy `frontend/` to Vercel.
- Backend: deploy `backend/` with `deployment/Dockerfile` on Railway or Render.
- Database: run `database/migrations/001_initial.sql`, then seed `database/seeds/worlds.sql` and `database/seeds/characters.sql`.

## Runbooks

- AI latency: inspect structured logs around Gemma adapter calls and retrieval ids.
- Factual grounding: check `sources_update` websocket events and RAG retrieval outputs.
- Branch bugs: inspect `/timelines/branches` and `/timelines/checkpoints`.
- Local port conflicts: run backend/frontend on alternate ports and set `NEXT_PUBLIC_API_URL`.

## Roadmap

Phase 2 world templates are scaffolded for Ancient Nalanda University, Shivaji Maharaj's court, Renaissance Florence, Ancient Egypt, and the French Revolution. Next work: production Supabase persistence, Chroma/pgvector deployment hardening, token-level streaming, timeline diff visualizer depth, and full auth guards.
