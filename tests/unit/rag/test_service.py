from unittest.mock import MagicMock

from langchain_core.documents import Document
from langchain_core.language_models.fake_chat_models import (
    GenericFakeChatModel,
)

from tax_accountant_ai.core.config import settings
from tax_accountant_ai.rag.service import RAGService


def create_test_document(
    chunk_id: str = "chunk-1",
) -> Document:
    return Document(
        page_content="Businesses exceeding the threshold may need VAT registration.",
        metadata={
            "document_id": "doc-1",
            "chunk_id": chunk_id,
            "source_title": "VAT Registration Guide",
            "authority": "Revenue Department",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "page_number": 3,
        },
    )


def test_answer_question_returns_structured_response() -> None:
    retriever = MagicMock()
    retriever.invoke.return_value = [
        create_test_document(),
    ]

    chat_model = GenericFakeChatModel(
        messages=iter(
    [
        (
            "Businesses exceeding the threshold may need "
            "to register for VAT [SOURCE 1]."
        )
    ]
)
    )

    service = RAGService(
        retriever=retriever,
        chat_model=chat_model,
        prompt_version=1,
    )

    response = service.answer_question(
        question="Who may need to register for VAT?",
        jurisdiction="TH",
        tax_type="VAT",
        tax_year=2026,
        language="English",
    )

    assert "register for VAT" in response.answer
    assert len(response.sources) == 1
    assert response.sources[0].document_id == "doc-1"
    assert response.sources[0].chunk_id == "chunk-1"
    assert response.sources[0].source_title == "VAT Registration Guide"
    assert response.sources[0].page_number == 3
    assert response.prompt_version == 1
    assert response.model_name == settings.ollama_chat_model


def test_answer_question_removes_duplicate_sources() -> None:
    retriever = MagicMock()

    duplicate_document = create_test_document(
        chunk_id="chunk-1",
    )

    retriever.invoke.return_value = [
        duplicate_document,
        duplicate_document,
    ]

    chat_model = GenericFakeChatModel(
        messages=iter(["Generated answer."])
    )

    service = RAGService(
        retriever=retriever,
        chat_model=chat_model,
    )

    response = service.answer_question(
        question="Test question",
        jurisdiction="TH",
        tax_type="VAT",
        tax_year=2026,
        language="English",
    )

    assert len(response.sources) == 1


def test_answer_question_returns_empty_sources_when_no_documents() -> None:
    retriever = MagicMock()
    retriever.invoke.return_value = []

    chat_model = GenericFakeChatModel(
    messages=iter(
        [
            (
                "Verified information was not found "
                "in the supplied context."
            )
        ]
    )
)

    service = RAGService(
        retriever=retriever,
        chat_model=chat_model,
    )

    response = service.answer_question(
        question="What is the VAT threshold?",
        jurisdiction="TH",
        tax_type="VAT",
        tax_year=2026,
        language="English",
    )

    assert response.sources == []
    assert "not found" in response.answer


def test_stream_answer_returns_generated_chunks() -> None:
    retriever = MagicMock()
    retriever.invoke.return_value = [
        create_test_document(),
    ]

    chat_model = GenericFakeChatModel(
    messages=iter(
        [
            (
                "Businesses may need "
                "to register for VAT."
            )
        ]
    )
)

    service = RAGService(
        retriever=retriever,
        chat_model=chat_model,
    )

    streamed_chunks = list(
        service.stream_answer(
            question="Who may need to register?",
            jurisdiction="TH",
            tax_type="VAT",
            tax_year=2026,
            language="English",
        )
    )

    complete_answer = "".join(streamed_chunks)

    assert streamed_chunks
    assert complete_answer == (
        "Businesses may need to register for VAT."
    )