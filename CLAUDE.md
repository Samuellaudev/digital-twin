# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

An AI Digital Twin — a chat interface where visitors interact with an AI representation of Samuel Lau. The AI responds based on personality/background data in `backend/data/`.

## Commands

### Frontend (Next.js)
```bash
cd frontend
npm run dev      # Dev server at http://localhost:3000
npm run build    # Production build
npm run lint     # ESLint
```

### Backend (FastAPI)
```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload   # Dev server at http://localhost:8000
```

Backend requires `OPENAI_API_KEY` in `backend/.env`.

## Architecture

**Data flow:** User message → `POST /chat` → backend loads session memory + personality prompt → OpenAI API call → response saved to memory → returned to frontend.

### Backend (`backend/app/`)
- `api/routes/chat.py` — chat endpoint; orchestrates memory, personality, and OpenAI services
- `services/openai_service.py` — wraps OpenAI SDK (model: `gpt-4o-mini`)
- `services/memory_service.py` — persists conversation history as JSON files in `backend/memory/` keyed by session UUID
- `services/personality_service.py` — builds system prompt from data loaded by `data_service.py`
- `services/data_service.py` — loads raw data files from `backend/data/` (LinkedIn PDF, facts JSON, style/summary TXT)
- `core/config.py` — settings and CORS (allows `localhost:3000`)

### Frontend (`frontend/`)
- `components/twin.tsx` — entire chat UI: session ID management, message list, input, auto-scroll
- `app/page.tsx` — renders `<Twin />`

Session continuity is maintained via a `session_id` (UUID) stored in frontend state and sent with every request.
