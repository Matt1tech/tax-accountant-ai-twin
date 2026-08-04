from collections.abc import Iterator

from langchain_core.documents import Document
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.retrievers import BaseRetriever

from tax_accountant_ai.core.config import settings
from tax_accountant_ai.rag.chain import create_rag_chain
from tax_accountant_ai.rag.schemas import RAGResponse, SourceReference


class RAGService:
    def __init__(
        self,
        retriever: BaseRetriever,
        chat_model: BaseChatModel,
        prompt_version: int = 1,
    ) -> None:
        self.prompt_version = prompt_version

        self.rag_chain = create_rag_chain(
            retriever=retriever,
            chat_model=chat_model,
            prompt_version=prompt_version,
        )
        
    def stream_answer(
        self,
        question: str,
        jurisdiction: str,
        tax_type: str,
        tax_year: int,
        language: str,
    ) -> Iterator[str]:
        for chunk in self.rag_chain.stream(
            {
                "question": question,
                "jurisdiction": jurisdiction,
                "tax_type": tax_type,
                "tax_year": tax_year,
                "language": language,
            }
        ):
            answer_chunk = chunk.get("answer")

            if isinstance(answer_chunk, str) and answer_chunk:
                yield answer_chunk

    def answer_question(
        self,
        question: str,
        jurisdiction: str,
        tax_type: str,
        tax_year: int,
        language: str,
    ) -> RAGResponse:
        result = self.rag_chain.invoke(
            {
                "question": question,
                "jurisdiction": jurisdiction,
                "tax_type": tax_type,
                "tax_year": tax_year,
                "language": language,
            }
        )

        sources = self._build_sources(
            result["documents"]
        )

        return RAGResponse(
            answer=result["answer"],
            sources=sources,
            prompt_version=self.prompt_version,
            model_name=settings.ollama_chat_model,
        )

    @staticmethod
    def _build_sources(
        documents: list[Document],
    ) -> list[SourceReference]:
        sources: list[SourceReference] = []
        seen_chunk_ids: set[str] = set()

        for document in documents:
            metadata = document.metadata
            chunk_id = str(metadata.get("chunk_id", ""))

            if chunk_id in seen_chunk_ids:
                continue

            seen_chunk_ids.add(chunk_id)

            sources.append(
                SourceReference(
                    document_id=str(
                        metadata.get("document_id", "")
                    ),
                    chunk_id=chunk_id,
                    source_title=str(
                        metadata.get(
                            "source_title",
                            "Unknown",
                        )
                    ),
                    authority=str(
                        metadata.get(
                            "authority",
                            "Unknown",
                        )
                    ),
                    jurisdiction=str(
                        metadata.get(
                            "jurisdiction",
                            "Unknown",
                        )
                    ),
                    tax_type=str(
                        metadata.get(
                            "tax_type",
                            "Unknown",
                        )
                    ),
                    page_number=metadata.get("page_number"),
                )
            )

        return sources