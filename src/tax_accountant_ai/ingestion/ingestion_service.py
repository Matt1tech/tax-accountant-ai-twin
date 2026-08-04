from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

from langchain_core.documents import Document

from tax_accountant_ai.ingestion.document_loader import load_document
from tax_accountant_ai.ingestion.metadata import TaxDocumentMetadata
from tax_accountant_ai.ingestion.metadata_enricher import enrich_documents
from tax_accountant_ai.ingestion.text_splitter import split_documents


def ingest_document(
    file_path: Path,
    tax_metadata: TaxDocumentMetadata,
    chunk_size: int = 800,
    chunk_overlap: int = 120,
) -> list[Document]:
    documents = load_document(file_path)
    enriched_documents = enrich_documents(documents, tax_metadata)

    chunks = split_documents(
        enriched_documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_index"] = index

        chunk_identity = (
            f"{file_path.resolve()}:"
            f"{index}:"
            f"{chunk.page_content}"
        )

        chunk.metadata["chunk_id"] = str(
            uuid5(NAMESPACE_URL, chunk_identity)
        )

    return chunks