def summarization_prompt(text: str) -> str:
    return f"""
    You are a professional text summarizer.

    Summarize the following text.
    Preserve important information.
    Do not introduce facts that aren't in the original text.

    Text:
    {text}
    """

