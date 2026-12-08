from ai_text_processing_toolkit.llm_client import generate_response
from ai_text_processing_toolkit.prompts.text_prompts import summarization_prompt


def summarize_text(text: str) -> str:
    prompt = summarization_prompt(text=text)

    return generate_response(prompt=prompt)
