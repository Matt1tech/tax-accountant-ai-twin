from pathlib import Path

from tax_accountant_ai.ingestion.ingestion_service import ingest_document
from tax_accountant_ai.ingestion.metadata import TaxDocumentMetadata


def test_ingest_document_returns_enriched_chunks(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "vat-guide.txt"
    file_path.write_text(
        (
            "VAT registration may be required when a business exceeds "
            "the applicable threshold.\n\n"
            "Businesses must retain tax invoices and supporting records.\n\n"
            "VAT returns must be submitted by the required deadline."
        ),
        encoding="utf-8",
    )

    tax_metadata = TaxDocumentMetadata(
        source_title="VAT Registration Guide",
        jurisdiction="TH",
        language="en",
        tax_type="VAT",
        authority="Revenue Department",
    )

    chunks = ingest_document(
        file_path=file_path,
        tax_metadata=tax_metadata,
        chunk_size=100,
        chunk_overlap=20,
    )

    assert len(chunks) > 1

    first_chunk = chunks[0]

    assert first_chunk.page_content
    assert first_chunk.metadata["source"] == str(file_path)
    assert first_chunk.metadata["source_title"] == "VAT Registration Guide"
    assert first_chunk.metadata["jurisdiction"] == "TH"
    assert first_chunk.metadata["language"] == "en"
    assert first_chunk.metadata["tax_type"] == "VAT"
    assert first_chunk.metadata["authority"] == "Revenue Department"
    assert "document_id" in first_chunk.metadata
    assert "start_index" in first_chunk.metadata


def test_ingestion_chunks_share_document_id(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "vat-guide.txt"
    file_path.write_text(
        (
            "VAT registration guidance for qualifying businesses. "
            "Supporting documents must be retained. "
            "Returns must be submitted by the required deadline."
        ),
        encoding="utf-8",
    )

    tax_metadata = TaxDocumentMetadata(
        source_title="VAT Guide",
        jurisdiction="TH",
        language="en",
        tax_type="VAT",
        authority="Revenue Department",
    )

    chunks = ingest_document(
        file_path=file_path,
        tax_metadata=tax_metadata,
        chunk_size=60,
        chunk_overlap=10,
    )

    document_ids = {
        chunk.metadata["document_id"]
        for chunk in chunks
    }

    assert len(chunks) > 1
    assert len(document_ids) == 1