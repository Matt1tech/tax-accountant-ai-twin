from pathlib import Path

from langchain_core.documents import Document

from tax_accountant_ai.ingestion.document_loader import load_document
from tax_accountant_ai.ingestion.metadata import TaxDocumentMetadata
from tax_accountant_ai.ingestion.metadata_enricher import enrich_documents
from tax_accountant_ai.ingestion.text_splitter import (
    DEFAULT_CHUNK_OVERLAP,
    DEFAULT_CHUNK_SIZE,
    split_documents,
)


def ingest_document(
    file_path: Path,
    tax_metadata: TaxDocumentMetadata,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int =  DEFAULT_CHUNK_OVERLAP,
) -> list[Document]:
    documents = load_document(file_path)

    enriched_documents = enrich_documents(
        documents,
        tax_metadata,
    )

    chunks = split_documents(
        enriched_documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    return chunks