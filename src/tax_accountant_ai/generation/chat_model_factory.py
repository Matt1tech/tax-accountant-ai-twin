from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

from tax_accountant_ai.core.config import settings


def create_chat_model() -> BaseChatModel:
    return ChatOllama(
        model=settings.ollama_chat_model,
        base_url=settings.ollama_base_url,
        temperature=0,
    )