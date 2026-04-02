# AI SEO Blog Generator

Local-first full-stack SEO blog generation system with real competitor retrieval and a lightweight local RAG pipeline.

## What It Does

- Accepts a target keyword
- Searches the web for relevant competitor pages
- Extracts headings and article sections from live pages
- Retrieves the most relevant content chunks with embeddings
- Detects search intent
- Expands primary, secondary, and long-tail keywords
- Identifies content gaps
- Generates an SEO-focused Markdown blog
- Calculates an SEO score with a detailed breakdown
- Explains why the content can rank

## Stack

- Frontend: React + Vite
- Backend: FastAPI
- Generation model: Ollama `tinyllama`
- Embeddings: Ollama `nomic-embed-text`
- Retrieval: DuckDuckGo HTML search + BeautifulSoup parsing + in-memory similarity search
- Storage: none

## Project Structure

- `frontend/` - React app and UI components
- `backend/` - FastAPI app, services, prompts, and tests

## Backend Features

- Real competitor search and page fetching
- HTML parsing for headings and content preview
- Local RAG retrieval over competitor content chunks
- Rule-based keyword expansion and intent detection
- SEO score and SEO score breakdown
- Ranking explanation engine

## Run Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

## Run Frontend

```bash
cd frontend
npm install
npm run dev
```

## Required Local Ollama Models

Install these before running the full pipeline:

```bash
ollama pull tinyllama
ollama pull nomic-embed-text
```

## App URLs

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
- Ollama API: `http://localhost:11434`

## Notes

- Web competitor retrieval currently uses DuckDuckGo HTML search results, not Google Search.
- If live retrieval fails, the backend falls back to mock competitor data so the app still works.
- Everything runs locally without a database.
