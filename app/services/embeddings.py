from functools import lru_cache

import langchain_huggingface

from app.core.config import settings


@lru_cache
def get_embeddings():
    # E5 models expect these prefixes on documents and questions
    return langchain_huggingface.HuggingFaceEmbeddings(
        model_name=settings.embedding_model,
        encode_kwargs={"prompt": "passage: ", "normalize_embeddings": True},
        query_encode_kwargs={"prompt": "query: ", "normalize_embeddings": True},
    )
