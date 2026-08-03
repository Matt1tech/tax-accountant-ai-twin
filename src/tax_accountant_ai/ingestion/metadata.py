from datetime import date
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class TaxDocumentMetadata(BaseModel):
    document_id: UUID = Field(default_factory=uuid4)

    source_title: str = Field(min_length=1)
    source_url: str | None = None

    jurisdiction: str = Field(min_length=2, max_length=2)
    language: str = Field(min_length=2, max_length=10)
    tax_type: str = Field(min_length=1)
    authority: str = Field(min_length=1)

    effective_date: date | None = None