import chromadb
from langchain_chroma import Chroma

from app.core.config import settings
from app.services.embeddings import get_embeddings


def get_vector_store(client=None, embeddings=None) -> Chroma:
    client = client or chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
    return Chroma(
        client=client,
        collection_name=settings.collection_name,
        embedding_function=embeddings or get_embeddings(),
        collection_metadata={"hnsw:space": "cosine"},
    )


def add_chunks(store: Chroma, chunks: list) -> int:
    # fixed ids: running the ingestion twice does not create duplicates
    store.add_documents(chunks, ids=[chunk.id for chunk in chunks])
    return len(chunks)


def get_retriever(store: Chroma):
    return store.as_retriever(search_kwargs={"k": settings.top_k})
