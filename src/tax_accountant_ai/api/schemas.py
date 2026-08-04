from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1)

    jurisdiction: str = Field(
        min_length=2,
        max_length=2,
    )

    tax_type: str = Field(min_length=1)
    tax_year: int = Field(ge=1900)

    document_language: str = Field(
        default="en",
        min_length=2,
        max_length=10,
    )

    response_language: str = Field(
        default="English",
        min_length=2,
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=20,
    )

    stream: bool = False