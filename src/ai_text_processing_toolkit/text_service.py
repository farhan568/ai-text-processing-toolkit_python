from ai_text_processing_toolkit.llm_client import (
    generate_response,
    generate_structured_response,
)
from ai_text_processing_toolkit.schemas import SentimentResult
from ai_text_processing_toolkit.prompts.text_prompts import (
    summarization_prompt,
    facts_prompt,
    rewrite_text_prompt,
    sentiment_prompt,
)


def summarize_text(text: str, request_id: str | None = None) -> str:
    prompt = summarization_prompt(text=text)

    return generate_response(prompt=prompt, request_id=request_id)


def tell_facts(topic: str) -> str:
    prompt = facts_prompt(text=topic)
    return generate_response(prompt=prompt)


def rewrite_text(text: str, tone: str, request_id: str | None = None) -> str:
    prompt = rewrite_text_prompt(text=text, tone=tone)
    return generate_response(prompt=prompt, request_id=request_id)


def analyze_sentiment(text: str) -> SentimentResult:
    prompt = sentiment_prompt(text)

    response = generate_structured_response(prompt, response_model=SentimentResult)
    return response
