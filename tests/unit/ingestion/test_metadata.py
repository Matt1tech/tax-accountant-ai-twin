from datetime import date
from uuid import UUID

import pytest
from pydantic import ValidationError

from tax_accountant_ai.ingestion.metadata import TaxDocumentMetadata


def test_create_tax_document_metadata() -> None:
    metadata = TaxDocumentMetadata(
        source_title="Corporate Income Tax Guide",
        source_url="https://example.gov/corporate-tax",
        jurisdiction="MY",
        language="en",
        tax_type="corporate_income_tax",
        authority="Inland Revenue Board of Malaysia",
        effective_date="2026-01-01",
    )

    assert isinstance(metadata.document_id, UUID)
    assert metadata.source_title == "Corporate Income Tax Guide"
    assert metadata.jurisdiction == "MY"
    assert metadata.language == "en"
    assert metadata.tax_type == "corporate_income_tax"
    assert metadata.effective_date == date(2026, 1, 1)


def test_document_id_is_generated_for_each_document() -> None:
    first_metadata = TaxDocumentMetadata(
        source_title="First Tax Guide",
        jurisdiction="MY",
        language="en",
        tax_type="corporate_income_tax",
        authority="Tax Authority",
    )

    second_metadata = TaxDocumentMetadata(
        source_title="Second Tax Guide",
        jurisdiction="MY",
        language="en",
        tax_type="corporate_income_tax",
        authority="Tax Authority",
    )

    assert first_metadata.document_id != second_metadata.document_id


def test_source_title_cannot_be_empty() -> None:
    with pytest.raises(ValidationError):
        TaxDocumentMetadata(
            source_title="",
            jurisdiction="MY",
            language="en",
            tax_type="corporate_income_tax",
            authority="Tax Authority",
        )


def test_jurisdiction_must_have_two_characters() -> None:
    with pytest.raises(ValidationError):
        TaxDocumentMetadata(
            source_title="Corporate Tax Guide",
            jurisdiction="Malaysia",
            language="en",
            tax_type="corporate_income_tax",
            authority="Tax Authority",
        )