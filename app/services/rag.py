from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from app.core.config import settings
from app.prompts.rag_prompt import RAG_PROMPT
from app.services.vector_store import get_retriever, get_vector_store


def format_context(docs: list) -> str:
    return "\n\n".join(
        f"[{d.metadata['source']}, page {d.metadata['page']}]\n{d.page_content}" for d in docs
    )


def get_llm():
    return ChatGroq(model=settings.llm_model, api_key=settings.groq_api_key, temperature=0)


def answer_question(question: str, retriever=None, llm=None) -> str:
    retriever = retriever or get_retriever(get_vector_store())
    docs = retriever.invoke(question)
    chain = RAG_PROMPT | (llm or get_llm()) | StrOutputParser()
    return chain.invoke({"context": format_context(docs), "question": question})
