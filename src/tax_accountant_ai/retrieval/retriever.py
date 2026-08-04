from langchain_core.retrievers import BaseRetriever
from langchain_qdrant import QdrantVectorStore
from qdrant_client import models

DEFAULT_TOP_K = 5


def build_tax_filter(
    jurisdiction: str,
    tax_type: str,
    language: str,
) -> models.Filter:
    return models.Filter(
        must=[
            models.FieldCondition(
                key="metadata.jurisdiction",
                match=models.MatchValue(value=jurisdiction),
            ),
            models.FieldCondition(
                key="metadata.tax_type",
                match=models.MatchValue(value=tax_type),
            ),
            models.FieldCondition(
                key="metadata.language",
                match=models.MatchValue(value=language),
            ),
        ]
    )


def create_retriever(
    vector_store: QdrantVectorStore,
    jurisdiction: str,
    tax_type: str,
    language: str,
    top_k: int = DEFAULT_TOP_K,
) -> BaseRetriever:
    tax_filter = build_tax_filter(
        jurisdiction=jurisdiction,
        tax_type=tax_type,
        language=language,
    )

    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": top_k,
            "filter": tax_filter,
        },
    )