# Irrigation RAG Assistant

An assistant that helps farmers and agricultural advisers find irrigation recommendations. Questions are asked in natural language and answered from two technical PDF guides using Retrieval-Augmented Generation (RAG).

## Features
- PDF extraction, cleaning, chunking and metadata
- Vector search with ChromaDB
- Answers limited to the retrieved context, with source and page
- REST API with JWT authentication
- Users and question history stored in PostgreSQL
- Unit and integration tests, Docker Compose setup

## Stack
Python 3.12, FastAPI, LangChain, ChromaDB, Sentence Transformers, Groq, PostgreSQL 16, SQLAlchemy, pytest, Docker.

## Architecture

```mermaid
flowchart LR
    subgraph Ingestion
        P[PDF files] --> C[Extract and clean] --> K[Chunks and metadata] --> E[E5 embeddings] --> V[(ChromaDB)]
    end
    subgraph Query
        U[User] -->|JWT| A[FastAPI] --> R[Top-K retriever]
        V --> R
        R --> Pr[Prompt] --> L[Groq LLM] --> A
        A --> DB[(PostgreSQL)]
    end
```

## Data sources
- [Small Acreage Irrigation Guide](https://extension.usu.edu/smallfarms/files/smallfarm-irr-guide.pdf)
- [4R's of Irrigation Management](https://extension.usu.edu/crops/research/4rs-of-irrigation-management.pdf)

## Project structure
```
app/
  main.py          FastAPI application, creates the tables at startup
  core/            settings, password hashing, JWT
  db/              database session and models
  schemas/         request and response validation
  api/             dependencies and routes
  services/        PDF, cleaning, chunking, embeddings, vector store, RAG, auth, history
  prompts/         the central RAG prompt
scripts/ingest.py  loads the PDFs into ChromaDB
tests/             unit and integration tests
```

## Installation

Requirements: Git, Docker with Docker Compose, and a [Groq API key](https://console.groq.com).

1. Create the environment file, then set `GROQ_API_KEY` and `JWT_SECRET` (generate one with `openssl rand -hex 32`):

        cp .env.example .env

2. Download the PDFs:

        curl -L -o data/pdfs/smallfarm-irr-guide.pdf https://extension.usu.edu/smallfarms/files/smallfarm-irr-guide.pdf
        curl -L -o data/pdfs/4rs-of-irrigation-management.pdf https://extension.usu.edu/crops/research/4rs-of-irrigation-management.pdf

3. Start the three containers:

        docker compose up --build -d

4. Load the documents (the first run downloads the embedding model):

        docker compose exec api python -m scripts.ingest

5. Open the interactive documentation: http://localhost:8000/docs

| Service | Address on your machine |
|---|---|
| API | localhost:8000 |
| ChromaDB | localhost:8001 |
| PostgreSQL | internal to Docker |

## Configuration (`.env`)

| Variable | Default | Role |
|---|---|---|
| `GROQ_API_KEY` | empty | Key for the LLM |
| `JWT_SECRET` | placeholder | Signs the tokens, must be changed |
| `JWT_EXPIRE_MINUTES` | 60 | Token lifetime |
| `LLM_MODEL` | `openai/gpt-oss-20b` | Groq model |
| `TOP_K` | 4 | Number of chunks retrieved |
| `CHUNK_SIZE` / `CHUNK_OVERLAP` | 1000 / 150 | Chunking, in characters |
| `EMBEDDING_MODEL` | `intfloat/multilingual-e5-small` | E5 family model |

After editing `.env`, run `docker compose up -d`. After changing chunking or the embedding model, clear the collection and ingest again. `docker compose down -v` does this, but it also deletes users and history.

## API

| Method | Route | Auth | Description |
|---|---|---|---|
| POST | `/auth/register` | No | Create an account (password: 8 to 72 characters) |
| POST | `/auth/login` | No | Get a JWT |
| GET | `/auth/me` | Yes | Current user |
| POST | `/query` | Yes | Ask a question (3 to 1000 characters) |
| GET | `/history?skip=0&limit=10` | Yes | Own history, newest first (limit up to 100) |
| GET | `/history/{id}` | Yes | One question and answer |

Errors: 401 missing or invalid token, 403 inactive user, 404 not found, 409 email already used, 422 invalid data, 503 assistant unavailable.

### Example
```bash
curl -X POST localhost:8000/auth/register -H "Content-Type: application/json" \
  -d '{"email":"farmer@example.com","password":"secret123"}'

curl -X POST localhost:8000/auth/login -H "Content-Type: application/json" \
  -d '{"email":"farmer@example.com","password":"secret123"}'

curl -X POST localhost:8000/query -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" -d '{"question":"How does drip irrigation save water?"}'
```

Other questions to try: "When should I irrigate?", "What are the 4R's of irrigation?", "Comment mesurer l'humidité du sol ?"

## Database

| Table | Columns |
|---|---|
| `users` | id, email (unique), hashed_password, is_active, created_at |
| `queries` | id, user_id (foreign key to users), question, answer, created_at |

One user has many queries. Users can only read their own.

## Technical choices
- **Extraction:** `pypdf`, simple and sufficient for text PDFs. It does not read text inside images.
- **Cleaning:** Unicode normalisation, re-joining hyphenated words, removing control characters, extra spaces and empty pages.
- **Chunking:** recursive splitting, 1000 characters with 150 overlap. It favours natural line and word boundaries, and the overlap keeps context across cuts. Chunking is done per page so each chunk has an exact page number.
- **Metadata:** source file, page number, chunk index.
- **Embeddings:** `multilingual-e5-small` is small, runs on CPU and supports French questions on English documents.
- **Vector store:** ChromaDB with cosine distance, persisted in a Docker volume. Fixed chunk ids prevent duplicates.
- **Top-K:** 4, a balance between enough context and noise.
- **LLM:** Groq, temperature 0 for stable answers.
- **Security:** bcrypt password hashing, expiring JWT.

## Tests

    python -m venv .venv
    source .venv/bin/activate      # Windows Git Bash: source .venv/Scripts/activate
    pip install -r requirements.txt
    pytest

The coverage report is shown in the terminal and written to `htmlcov/index.html`. The run fails below 80% coverage of `app/services`.

- `tests/unit`: extraction, cleaning, chunking, metadata, embeddings configuration, Top-K, hashing, JWT.
- `tests/integration`: registration, login, 401/403, `/query`, history isolation, pagination, persistence.

Tests use SQLite, a fake embedding model and a fake LLM, so they need no API key or running container. They do not measure answer quality.

## Troubleshooting

| Problem | Fix |
|---|---|
| `/query` returns 503 | Read `docker compose logs api`; check the Groq key, model and quota |
| Assistant says it does not know | Run the ingestion, check both PDFs are in `data/pdfs/` |
| Port already in use | Change the left-hand port in `docker-compose.yml` |
| Code change not visible | `docker compose up --build -d` |

## Limitations
- Each question is independent; there is no conversation memory.
- Tables are created at startup; there are no database migrations.
- The database password in `docker-compose.yml` is for local development only.