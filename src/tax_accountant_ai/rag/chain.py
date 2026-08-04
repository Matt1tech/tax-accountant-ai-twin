from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.retrievers import BaseRetriever
from langchain_core.runnables import (
    Runnable,
    RunnableLambda,
    RunnablePassthrough,
)

from tax_accountant_ai.generation.prompt_loader import (
    create_tax_answer_prompt,
)
from tax_accountant_ai.rag.context_builder import format_documents


def create_rag_chain(
    retriever: BaseRetriever,
    chat_model: BaseChatModel,
    prompt_version: int = 1,
) -> Runnable[dict[str, Any], dict[str, Any]]:
    prompt = create_tax_answer_prompt(version=prompt_version)

    retrieve_documents = RunnableLambda(
        lambda inputs: retriever.invoke(inputs["question"])
    )

    prepare_prompt_input = RunnableLambda(
        lambda inputs: {
            "question": inputs["question"],
            "context": inputs["context"],
            "jurisdiction": inputs["jurisdiction"],
            "tax_type": inputs["tax_type"],
            "tax_year": inputs["tax_year"],
            "language": inputs["language"],
        }
    )

    answer_chain = (
        prepare_prompt_input
        | prompt
        | chat_model
        | StrOutputParser()
    )

    return (
        RunnablePassthrough.assign(
            documents=retrieve_documents,
        )
        | RunnablePassthrough.assign(
            context=lambda inputs: format_documents(
                inputs["documents"]
            ),
        )
        | RunnablePassthrough.assign(
            answer=answer_chain,
        )
    )