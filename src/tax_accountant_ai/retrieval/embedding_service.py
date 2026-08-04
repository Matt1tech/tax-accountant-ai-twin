from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings


def embed_documents(
    documents: list[Document],
    embedding_model: Embeddings,
) -> list[list[float]]:
    texts = [
        document.page_content
        for document in documents
    ]

    return embedding_model.embed_documents(texts)


def embed_query(
    question: str,
    embedding_model: Embeddings,
) -> list[float]:
    return embedding_model.embed_query(question)