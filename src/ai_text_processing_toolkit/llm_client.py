from typing import TypeVar
from pydantic import BaseModel
from openai import OpenAI
from ai_text_processing_toolkit.config import get_config

config = get_config()

client = OpenAI(
    api_key=config["api_key"],
    base_url=config["base_url"],
)


def generate_response(prompt: str):
    response = client.chat.completions.create(
        model=config["model"], messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content or ""


T = TypeVar("T", bound=BaseModel)


def generate_structured_response(
    prompt: str,
    response_model: type[T],
) -> T:
    completion = client.chat.completions.parse(
        model=config["model"],
        messages=[{"role": "user", "content": prompt}],
        response_format=response_model,
    )

    parsed = completion.choices[0].message.parsed

    if parsed is None:
        raise ValueError("The model did not return structured output")

    return parsed
