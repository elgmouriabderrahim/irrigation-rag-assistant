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

