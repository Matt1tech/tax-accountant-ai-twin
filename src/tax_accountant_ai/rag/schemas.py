from pydantic import BaseModel, Field


class SourceReference(BaseModel):
    document_id: str
    chunk_id: str
    source_title: str
    authority: str
    jurisdiction: str
    tax_type: str
    page_number: int | None = None


class RAGResponse(BaseModel):
    answer: str = Field(min_length=1)
    sources: list[SourceReference]
    prompt_version: int
    model_name: str