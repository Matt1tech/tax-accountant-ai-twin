from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_qdrant import QdrantVectorStore

from tax_accountant_ai.api.schemas import QuestionRequest
from tax_accountant_ai.core.dependencies import (
    get_chat_model,
    get_vector_store,
)
from tax_accountant_ai.rag.schemas import RAGResponse
from tax_accountant_ai.rag.service import RAGService
from tax_accountant_ai.retrieval.retriever import create_retriever

router = APIRouter(
    prefix="/questions",
    tags=["Questions"],
)


VectorStoreDependency = Annotated[
    QdrantVectorStore,
    Depends(get_vector_store),
]

ChatModelDependency = Annotated[
    BaseChatModel,
    Depends(get_chat_model),
]


@router.post(
    "/ask",
    response_model=None,
)
def ask_question(
    request: QuestionRequest,
    vector_store: VectorStoreDependency,
    chat_model: ChatModelDependency,
) -> RAGResponse | StreamingResponse:
    retriever = create_retriever(
        vector_store=vector_store,
        jurisdiction=request.jurisdiction,
        tax_type=request.tax_type,
        language=request.document_language,
        top_k=request.top_k,
    )

    rag_service = RAGService(
        retriever=retriever,
        chat_model=chat_model,
        prompt_version=1,
    )

    if request.stream:
        return StreamingResponse(
            rag_service.stream_answer(
                question=request.question,
                jurisdiction=request.jurisdiction,
                tax_type=request.tax_type,
                tax_year=request.tax_year,
                language=request.response_language,
            ),
            media_type="text/plain",
        )

    return rag_service.answer_question(
        question=request.question,
        jurisdiction=request.jurisdiction,
        tax_type=request.tax_type,
        tax_year=request.tax_year,
        language=request.response_language,
    )