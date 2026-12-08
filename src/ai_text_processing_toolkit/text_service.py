from ai_text_processing_toolkit.llm_client import generate_response
from ai_text_processing_toolkit.prompts.text_prompts import (
    summarization_prompt,
    facts_prompt,
    rewrite_text_prompt,
)


def summarize_text(text: str) -> str:
    prompt = summarization_prompt(text=text)

    return generate_response(prompt=prompt)


def tell_facts(topic: str) -> str:
    prompt = facts_prompt(text=topic)
    return generate_response(prompt=prompt)


def rewrite_text(text: str, tone: str) -> str:
    prompt = rewrite_text_prompt(text=text, tone=tone)
    return generate_response(prompt=prompt)
