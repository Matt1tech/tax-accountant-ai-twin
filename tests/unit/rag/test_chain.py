from unittest.mock import MagicMock

from langchain_core.documents import Document
from langchain_core.language_models.fake_chat_models import (
    GenericFakeChatModel,
)

from tax_accountant_ai.rag.chain import create_rag_chain


def test_rag_chain_returns_expected_output() -> None:
    retriever = MagicMock()

    documents = [
        Document(
            page_content="VAT registration is required.",
            metadata={
                "source_title": "VAT Guide",
                "authority": "Revenue Department",
                "jurisdiction": "TH",
                "tax_type": "VAT",
                "page_number": 1,
                "chunk_id": "chunk-1",
                "document_id": "doc-1",
            },
        )
    ]

    retriever.invoke.return_value = documents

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

    chain = create_rag_chain(
        retriever=retriever,
        chat_model=chat_model,
        prompt_version=1,
    )

    result = chain.invoke(
        {
            "question": "Who must register for VAT?",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "language": "English",
        }
    )

    assert result["answer"] == (
    "Businesses exceeding the threshold may need "
    "to register for VAT [SOURCE 1]."
)

    assert result["documents"] == documents
    assert "[SOURCE 1]" in result["context"]
    assert "VAT registration is required." in result["context"]

    retriever.invoke.assert_called_once_with(
        "Who must register for VAT?"
    )


def test_rag_chain_preserves_input_values() -> None:
    retriever = MagicMock()
    retriever.invoke.return_value = [
        Document(
            page_content="VAT guidance.",
            metadata={},
        )
    ]

    chat_model = GenericFakeChatModel(
        messages=iter(["Generated answer"])
    )

    chain = create_rag_chain(
        retriever=retriever,
        chat_model=chat_model,
        prompt_version=1,
    )

    result = chain.invoke(
        {
            "question": "Test question",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "language": "English",
        }
    )

    assert result["question"] == "Test question"
    assert result["jurisdiction"] == "TH"
    assert result["tax_type"] == "VAT"
    assert result["tax_year"] == 2026
    assert result["language"] == "English"
    assert result["answer"] == "Generated answer"


def test_rag_chain_handles_no_retrieved_documents() -> None:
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

    chain = create_rag_chain(
        retriever=retriever,
        chat_model=chat_model,
        prompt_version=1,
    )

    result = chain.invoke(
        {
            "question": "What is the VAT threshold?",
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "language": "English",
        }
    )

    assert result["documents"] == []
    assert result["context"] == ""
    assert result["answer"] == (
    "Verified information was not found "
    "in the supplied context."
)