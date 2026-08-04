from langchain_core.embeddings import Embeddings
from langchain_ollama import OllamaEmbeddings

from tax_accountant_ai.core.config import settings


def create_embedding_model() -> Embeddings:
    return OllamaEmbeddings(
        model=settings.ollama_embedding_model,
        base_url=settings.ollama_base_url,
    )