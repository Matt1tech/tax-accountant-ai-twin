from langchain_core.documents import Document

from tax_accountant_ai.rag.context_builder import format_documents


def test_format_documents_includes_source_metadata() -> None:
    documents = [
        Document(
            page_content="Businesses may need to register for VAT.",
            metadata={
                "source_title": "VAT Registration Guide",
                "authority": "Revenue Department",
                "jurisdiction": "TH",
                "tax_type": "VAT",
                "page_number": 3,
            },
        )
    ]

    context = format_documents(documents)

    assert "[SOURCE 1]" in context
    assert "Title: VAT Registration Guide" in context
    assert "Authority: Revenue Department" in context
    assert "Jurisdiction: TH" in context
    assert "Tax type: VAT" in context
    assert "Page: 3" in context
    assert "Businesses may need to register for VAT." in context


def test_format_documents_numbers_multiple_sources() -> None:
    documents = [
        Document(
            page_content="First tax passage.",
            metadata={},
        ),
        Document(
            page_content="Second tax passage.",
            metadata={},
        ),
    ]

    context = format_documents(documents)

    assert "[SOURCE 1]" in context
    assert "[SOURCE 2]" in context
    assert "First tax passage." in context
    assert "Second tax passage." in context


def test_format_documents_uses_fallback_metadata() -> None:
    documents = [
        Document(
            page_content="Tax guidance.",
            metadata={},
        )
    ]

    context = format_documents(documents)

    assert "Title: Unknown" in context
    assert "Authority: Unknown" in context
    assert "Jurisdiction: Unknown" in context
    assert "Tax type: Unknown" in context
    assert "Page: N/A" in context


def test_format_documents_returns_empty_string_for_no_documents() -> None:
    context = format_documents([])

    assert context == ""