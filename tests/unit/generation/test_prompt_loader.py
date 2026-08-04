import re
from pathlib import Path

import pytest

from tax_accountant_ai.generation.prompt_loader import (
    create_tax_answer_prompt,
    load_prompt_config,
)


def test_load_prompt_config_returns_expected_metadata() -> None:
    config = load_prompt_config(
        prompt_name="tax_answer",
        version=1,
    )

    assert config["name"] == "tax_answer"
    assert config["version"] == 1
    assert config["status"] == "baseline"
    assert "system_prompt" in config
    assert "human_prompt" in config


def test_create_tax_answer_prompt_formats_messages() -> None:
    prompt = create_tax_answer_prompt(version=1)

    prompt_value = prompt.invoke(
        {
            "jurisdiction": "TH",
            "tax_type": "VAT",
            "tax_year": 2026,
            "language": "English",
            "context": "[SOURCE 1]\nVAT guidance.",
            "question": "Who must register for VAT?",
        }
    )

    messages = prompt_value.messages

    assert len(messages) == 2

    assert "Jurisdiction: TH" in messages[0].content
    assert "Tax type: VAT" in messages[0].content
    assert "Tax year: 2026" in messages[0].content
    assert "[SOURCE 1]" in messages[0].content

    assert (
        messages[1].content
        == "Question: Who must register for VAT?\n"
    )


def test_missing_prompt_version_raises_file_not_found() -> None:
    missing_path = (
        Path("prompts")
        / "tax_answer"
        / "v999.yaml"
    )

    with pytest.raises(
        FileNotFoundError,
        match=re.escape(str(missing_path)),
    ):
        load_prompt_config(
            prompt_name="tax_answer",
            version=999,
        )