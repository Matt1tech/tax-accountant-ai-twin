from pathlib import Path

from langchain_core.documents import Document
from pypdf import PdfReader

SUPPORTED_FILE_TYPES = {".txt", ".md", ".pdf"}


def load_document(file_path: Path) -> list[Document]:
    suffix = file_path.suffix.lower()

    if suffix not in SUPPORTED_FILE_TYPES:
        raise ValueError(f"Unsupported file type: {suffix}")

    if suffix == ".pdf":
        return _load_pdf(file_path)

    return _load_text(file_path)


def _load_text(file_path: Path) -> list[Document]:
    content = file_path.read_text(encoding="utf-8")

    return [
        Document(
            page_content=content,
            metadata={
                "source": str(file_path),
                "file_name": file_path.name,
                "file_type": file_path.suffix.lower(),
            },
        )
    ]


def _load_pdf(file_path: Path) -> list[Document]:
    reader = PdfReader(file_path)
    documents: list[Document] = []

    for page_index, page in enumerate(reader.pages):
        content = page.extract_text() or ""

        if not content.strip():
            continue

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": str(file_path),
                    "file_name": file_path.name,
                    "file_type": ".pdf",
                    "page": page_index,
                    "page_number": page_index + 1,
                },
            )
        )

    return documents