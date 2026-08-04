from langchain_ollama import ChatOllama

from tax_accountant_ai.core.config import settings
from tax_accountant_ai.generation.chat_model_factory import (
    create_chat_model,
)


def test_create_chat_model_returns_chat_ollama() -> None:
    model = create_chat_model()

    assert isinstance(model, ChatOllama)


def test_chat_model_uses_configured_model_name() -> None:
    model = create_chat_model()

    assert model.model == settings.ollama_chat_model


def test_chat_model_temperature_is_zero() -> None:
    model = create_chat_model()

    assert model.temperature == 0