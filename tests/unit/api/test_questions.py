from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from tax_accountant_ai.main import app
from tax_accountant_ai.rag.schemas import (
    RAGResponse,
    SourceReference,
)

client = TestClient(app)


@patch("tax_accountant_ai.api.questions.RAGService")
@patch("tax_accountant_ai.api.questions.create_retriever")
def test_ask_question_returns_response(
    mock_create_retriever: MagicMock,
    mock_rag_service: MagicMock,
) -> None:
    mock_create_retriever.return_value = MagicMock()

    mock_service = MagicMock()

    mock_service.answer_question.return_value = RAGResponse(
        answer="Businesses may need to register for VAT.",
        sources=[
            SourceReference(
                document_id="doc-1",
                chunk_id="chunk-1",
                source_title="VAT Guide",
                authority="Revenue Department",
                jurisdiction="TH",
                tax_type="VAT",
                page_number=1,
            )
        ],
        prompt_version=1,
        model_name="qwen2.5:3b",
    )

    mock_rag_service.return_value = mock_service

    response = client.post(
        "/questions/ask",
        json={
            "question": "Who must register for VAT?",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "document_language": "en",
            "response_language": "English",
            "top_k": 2,
            "stream": False,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["answer"] == (
        "Businesses may need to register for VAT."
    )

    assert data["prompt_version"] == 1
    assert data["model_name"] == "qwen2.5:3b"
    assert len(data["sources"]) == 1


def test_validation_error() -> None:
    response = client.post(
        "/questions/ask",
        json={
            "question": "",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "document_language": "en",
            "response_language": "English",
            "top_k": 2,
            "stream": False,
        },
    )

    assert response.status_code == 422


@patch("tax_accountant_ai.api.questions.RAGService")
@patch("tax_accountant_ai.api.questions.create_retriever")
def test_streaming_endpoint(
    mock_create_retriever: MagicMock,
    mock_rag_service: MagicMock,
) -> None:
    mock_create_retriever.return_value = MagicMock()

    mock_service = MagicMock()

    mock_service.stream_answer.return_value = iter(
        [
            "Businesses ",
            "must ",
            "register ",
            "for VAT.",
        ]
    )

    mock_rag_service.return_value = mock_service

    response = client.post(
        "/questions/ask",
        json={
            "question": "Who must register?",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "document_language": "en",
            "response_language": "English",
            "top_k": 2,
            "stream": True,
        },
    )

    assert response.status_code == 200

    assert (
        response.text
        == "Businesses must register for VAT."
    )