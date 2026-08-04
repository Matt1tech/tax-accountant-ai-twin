from unittest.mock import MagicMock, patch

from langchain_core.documents import Document

from tax_accountant_ai.core.config import settings
from tax_accountant_ai.retrieval.vector_store import (
    EMBEDDING_DIMENSION,
    add_documents,
    create_qdrant_client,
    create_vector_store,
)


@patch("tax_accountant_ai.retrieval.vector_store.QdrantClient")
def test_create_qdrant_client_uses_configured_path(
    mock_client: MagicMock,
) -> None:
    create_qdrant_client()

    mock_client.assert_called_once_with(
        path=settings.qdrant_path,
    )


@patch("tax_accountant_ai.retrieval.vector_store.QdrantVectorStore")
@patch("tax_accountant_ai.retrieval.vector_store.ensure_collection")
@patch("tax_accountant_ai.retrieval.vector_store.create_qdrant_client")
def test_create_vector_store(
    mock_create_client: MagicMock,
    mock_ensure_collection: MagicMock,
    mock_vector_store: MagicMock,
) -> None:
    embedding_model = MagicMock()
    client = MagicMock()

    mock_create_client.return_value = client

    create_vector_store(embedding_model)

    mock_ensure_collection.assert_called_once_with(client)

    mock_vector_store.assert_called_once_with(
        client=client,
        collection_name=settings.qdrant_collection,
        embedding=embedding_model,
    )


def test_add_documents_uses_chunk_ids() -> None:
    vector_store = MagicMock()

    vector_store.add_documents.return_value = [
        "chunk-1",
        "chunk-2",
    ]

    documents = [
        Document(
            page_content="First tax chunk.",
            metadata={"chunk_id": "chunk-1"},
        ),
        Document(
            page_content="Second tax chunk.",
            metadata={"chunk_id": "chunk-2"},
        ),
    ]

    ids = add_documents(
        vector_store,
        documents,
    )

    vector_store.add_documents.assert_called_once_with(
        documents=documents,
        ids=["chunk-1", "chunk-2"],
    )

    assert ids == [
        "chunk-1",
        "chunk-2",
    ]


def test_embedding_dimension_constant() -> None:
    assert EMBEDDING_DIMENSION == 768