from functools import lru_cache

from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_qdrant import QdrantVectorStore

from tax_accountant_ai.generation.chat_model_factory import (
    create_chat_model,
)
from tax_accountant_ai.retrieval.embedding_factory import (
    create_embedding_model,
)
from tax_accountant_ai.retrieval.vector_store import (
    create_vector_store,
)


@lru_cache
def get_embedding_model() -> Embeddings:
    return create_embedding_model()


@lru_cache
def get_vector_store() -> QdrantVectorStore:
    return create_vector_store(
        embedding_model=get_embedding_model()
    )


@lru_cache
def get_chat_model() -> BaseChatModel:
    return create_chat_model()