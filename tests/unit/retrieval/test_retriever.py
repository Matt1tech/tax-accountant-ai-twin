from unittest.mock import MagicMock

from tax_accountant_ai.retrieval.retriever import (
    DEFAULT_TOP_K,
    create_retriever,
)


def test_create_retriever_calls_as_retriever() -> None:
    vector_store = MagicMock()

    create_retriever(
        vector_store=vector_store,
        jurisdiction="TH",
        tax_type="VAT",
        language="en",
    )

    vector_store.as_retriever.assert_called_once()


def test_create_retriever_uses_default_top_k() -> None:
    vector_store = MagicMock()

    create_retriever(
        vector_store=vector_store,
        jurisdiction="TH",
        tax_type="VAT",
        language="en",
    )

    kwargs = vector_store.as_retriever.call_args.kwargs

    assert kwargs["search_kwargs"]["k"] == DEFAULT_TOP_K


def test_create_retriever_uses_custom_top_k() -> None:
    vector_store = MagicMock()

    create_retriever(
        vector_store=vector_store,
        jurisdiction="TH",
        tax_type="VAT",
        language="en",
        top_k=10,
    )

    kwargs = vector_store.as_retriever.call_args.kwargs

    assert kwargs["search_kwargs"]["k"] == 10


def test_create_retriever_adds_metadata_filters() -> None:
    vector_store = MagicMock()

    create_retriever(
        vector_store=vector_store,
        jurisdiction="TH",
        tax_type="VAT",
        language="en",
    )

    kwargs = vector_store.as_retriever.call_args.kwargs

    query_filter = kwargs["search_kwargs"]["filter"]

    conditions = query_filter.must

    assert len(conditions) == 3

    assert conditions[0].key == "metadata.jurisdiction"
    assert conditions[0].match.value == "TH"

    assert conditions[1].key == "metadata.tax_type"
    assert conditions[1].match.value == "VAT"

    assert conditions[2].key == "metadata.language"
    assert conditions[2].match.value == "en"