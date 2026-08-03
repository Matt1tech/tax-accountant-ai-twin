from pathlib import Path

import pytest

from tax_accountant_ai.ingestion.document_loader import load_document


def test_load_txt_document(tmp_path: Path) -> None:
    file_path = tmp_path / "vat-guide.txt"
    file_path.write_text(
        "Businesses may need to register for VAT.",
        encoding="utf-8",
    )

    documents = load_document(file_path)

    assert len(documents) == 1
    assert documents[0].page_content == (
        "Businesses may need to register for VAT."
    )
    assert documents[0].metadata["source"] == str(file_path)


def test_load_markdown_document(tmp_path: Path) -> None:
    file_path = tmp_path / "vat-guide.md"
    file_path.write_text(
        "# VAT Registration\n\nRegistration guidance.",
        encoding="utf-8",
    )

    documents = load_document(file_path)

    assert len(documents) == 1
    assert "# VAT Registration" in documents[0].page_content


def test_unsupported_document_type_fails(tmp_path: Path) -> None:
    file_path = tmp_path / "tax-guide.docx"
    file_path.write_text("Unsupported content.", encoding="utf-8")

    with pytest.raises(
        ValueError,
        match="Unsupported file type",
    ):
        load_document(file_path)