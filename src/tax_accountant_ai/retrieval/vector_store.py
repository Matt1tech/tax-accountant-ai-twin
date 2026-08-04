from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

from tax_accountant_ai.core.config import settings

EMBEDDING_DIMENSION = 768


def create_qdrant_client() -> QdrantClient:
    return QdrantClient(path=settings.qdrant_path)


def ensure_collection(client: QdrantClient) -> None:
    if client.collection_exists(settings.qdrant_collection):
        return

    client.create_collection(
        collection_name=settings.qdrant_collection,
        vectors_config=VectorParams(
            size=EMBEDDING_DIMENSION,
            distance=Distance.COSINE,
        ),
    )


def create_vector_store(
    embedding_model: Embeddings,
) -> QdrantVectorStore:
    client = create_qdrant_client()

    ensure_collection(client)

    return QdrantVectorStore(
        client=client,
        collection_name=settings.qdrant_collection,
        embedding=embedding_model,
    )


def add_documents(
    vector_store: QdrantVectorStore,
    documents: list[Document],
) -> list[str]:
    ids = [
        document.metadata["chunk_id"]
        for document in documents
    ]

    return vector_store.add_documents(
        documents=documents,
        ids=ids,
    )