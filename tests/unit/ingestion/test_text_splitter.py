from langchain_core.documents import Document

from tax_accountant_ai.ingestion.text_splitter import split_documents


def test_split_documents_creates_multiple_chunks() -> None:
    document = Document(
        page_content=(
            "VAT registration requirements apply to qualifying businesses. "
            "Businesses must retain supporting tax records. "
            "VAT returns must be filed by the applicable deadline. "
            "Input VAT claims require valid supporting evidence."
        ),
        metadata={"source": "vat-guide.txt"},
    )

    chunks = split_documents(
        [document],
        chunk_size=100,
        chunk_overlap=20,
    )

    assert len(chunks) > 1
    assert all(chunk.page_content for chunk in chunks)


def test_split_documents_preserves_metadata() -> None:
    document = Document(
        page_content=(
            "VAT registration requirements apply to qualifying businesses. "
            "Businesses must retain supporting documents."
        ),
        metadata={
            "source": "vat-guide.txt",
            "jurisdiction": "TH",
            "tax_type": "VAT",
        },
    )

    chunks = split_documents(
        [document],
        chunk_size=60,
        chunk_overlap=10,
    )

    for chunk in chunks:
        assert chunk.metadata["source"] == "vat-guide.txt"
        assert chunk.metadata["jurisdiction"] == "TH"
        assert chunk.metadata["tax_type"] == "VAT"


def test_split_documents_adds_start_index() -> None:
    document = Document(
        page_content=(
            "First VAT paragraph with registration guidance.\n\n"
            "Second VAT paragraph with filing guidance."
        )
    )

    chunks = split_documents(
        [document],
        chunk_size=50,
        chunk_overlap=10,
    )

    assert len(chunks) > 1
    assert all("start_index" in chunk.metadata for chunk in chunks)
    assert chunks[0].metadata["start_index"] == 0


def test_short_document_remains_one_chunk() -> None:
    document = Document(
        page_content="Short VAT guidance.",
        metadata={"source": "short.txt"},
    )

    chunks = split_documents(
        [document],
        chunk_size=800,
        chunk_overlap=120,
    )

    assert len(chunks) == 1
    assert chunks[0].page_content == "Short VAT guidance."