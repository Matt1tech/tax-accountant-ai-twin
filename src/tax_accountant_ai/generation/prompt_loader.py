from pathlib import Path
from typing import Any

import yaml
from langchain_core.prompts import ChatPromptTemplate

PROMPT_ROOT = Path("prompts")


def load_prompt_config(
    prompt_name: str,
    version: int,
) -> dict[str, Any]:
    prompt_path = (
        PROMPT_ROOT
        / prompt_name
        / f"v{version}.yaml"
    )

    if not prompt_path.exists():
        raise FileNotFoundError(
            f"Prompt version not found: {prompt_path}"
        )

    with prompt_path.open(
        "r",
        encoding="utf-8",
    ) as prompt_file:
        config = yaml.safe_load(prompt_file)

    return config


def create_tax_answer_prompt(
    version: int = 1,
) -> ChatPromptTemplate:
    config = load_prompt_config(
        prompt_name="tax_answer",
        version=version,
    )

    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                config["system_prompt"],
            ),
            (
                "human",
                config["human_prompt"],
            ),
        ]
    )