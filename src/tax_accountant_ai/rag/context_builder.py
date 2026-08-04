from langchain_core.documents import Document


def format_documents(documents: list[Document]) -> str:
    formatted_sources: list[str] = []

    for index, document in enumerate(documents, start=1):
        metadata = document.metadata

        formatted_sources.append(
            "\n".join(
                [
                    f"[SOURCE {index}]",
                    f"Title: {metadata.get('source_title', 'Unknown')}",
                    f"Authority: {metadata.get('authority', 'Unknown')}",
                    f"Jurisdiction: {metadata.get('jurisdiction', 'Unknown')}",
                    f"Tax type: {metadata.get('tax_type', 'Unknown')}",
                    f"Page: {metadata.get('page_number', 'N/A')}",
                    f"Content: {document.page_content}",
                ]
            )
        )

    return "\n\n".join(formatted_sources)