import chromadb
import langchain_huggingface
from langchain_core.documents import Document
from langchain_core.language_models import FakeListChatModel

from app.core.config import settings
from app.services import embeddings, rag, vector_store


def test_embeddings_configuration(monkeypatch):
    monkeypatch.setattr(langchain_huggingface, "HuggingFaceEmbeddings", lambda **kwargs: kwargs)
    embeddings.get_embeddings.cache_clear()
    config = embeddings.get_embeddings()
    embeddings.get_embeddings.cache_clear()
    assert config["model_name"] == settings.embedding_model
    assert config["query_encode_kwargs"]["prompt"] == "query: "


def test_top_k_retrieval_and_answer(fake_embeddings):
    store = vector_store.get_vector_store(chromadb.EphemeralClient(), fake_embeddings)
    chunks = [
        Document(page_content=f"text {i}", metadata={"source": "a.pdf", "page": i}, id=str(i))
        for i in range(10)
    ]
    assert vector_store.add_chunks(store, chunks) == 10
    retriever = vector_store.get_retriever(store)
    assert len(retriever.invoke("text 1")) == settings.top_k
    llm = FakeListChatModel(responses=["drip irrigation"])
    assert rag.answer_question("How?", retriever, llm) == "drip irrigation"


def test_context_contains_source():
    doc = Document(page_content="abc", metadata={"source": "a.pdf", "page": 2})
    assert rag.format_context([doc]) == "[a.pdf, page 2]\nabc"


def test_llm_uses_configured_model(monkeypatch):
    monkeypatch.setattr(settings, "groq_api_key", "test")
    assert rag.get_llm().model_name == settings.llm_model
