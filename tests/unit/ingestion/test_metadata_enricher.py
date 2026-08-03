from langchain_core.documents import Document

from tax_accountant_ai.ingestion.metadata import TaxDocumentMetadata
from tax_accountant_ai.ingestion.metadata_enricher import enrich_documents


def test_enrich_documents_adds_tax_metadata() -> None:
    documents = [
        Document(
            page_content="VAT registration guidance.",
            metadata={
                "source": "vat-guide.txt",
                "page_number": 1,
            },
        )
    ]

    tax_metadata = TaxDocumentMetadata(
        source_title="VAT Registration Guide",
        jurisdiction="TH",
        language="en",
        tax_type="VAT",
        authority="Revenue Department",
    )

    enriched_documents = enrich_documents(
        documents,
        tax_metadata,
    )

    metadata = enriched_documents[0].metadata

    assert metadata["source_title"] == "VAT Registration Guide"
    assert metadata["jurisdiction"] == "TH"
    assert metadata["language"] == "en"
    assert metadata["tax_type"] == "VAT"
    assert metadata["authority"] == "Revenue Department"


def test_enrich_documents_preserves_existing_metadata() -> None:
    documents = [
        Document(
            page_content="VAT guidance.",
            metadata={
                "source": "vat-guide.pdf",
                "page_number": 4,
            },
        )
    ]

    tax_metadata = TaxDocumentMetadata(
        source_title="VAT Guide",
        jurisdiction="TH",
        language="en",
        tax_type="VAT",
        authority="Revenue Department",
    )

    enriched_documents = enrich_documents(
        documents,
        tax_metadata,
    )

    metadata = enriched_documents[0].metadata

    assert metadata["source"] == "vat-guide.pdf"
    assert metadata["page_number"] == 4
    assert metadata["jurisdiction"] == "TH"


def test_enrich_documents_uses_same_document_id() -> None:
    documents = [
        Document(page_content="First page."),
        Document(page_content="Second page."),
    ]

    tax_metadata = TaxDocumentMetadata(
        source_title="VAT Guide",
        jurisdiction="TH",
        language="en",
        tax_type="VAT",
        authority="Revenue Department",
    )

    enriched_documents = enrich_documents(
        documents,
        tax_metadata,
    )

    first_document_id = enriched_documents[0].metadata["document_id"]
    second_document_id = enriched_documents[1].metadata["document_id"]

    assert first_document_id == second_document_id