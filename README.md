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

