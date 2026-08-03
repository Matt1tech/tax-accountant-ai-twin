from langchain_core.documents import Document

from tax_accountant_ai.ingestion.metadata import TaxDocumentMetadata


def enrich_documents(
    documents: list[Document],
    tax_metadata: TaxDocumentMetadata,
) -> list[Document]:
    metadata_values = tax_metadata.model_dump(mode="json")

    for document in documents:
        document.metadata.update(metadata_values)

    return documents