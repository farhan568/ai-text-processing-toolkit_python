def summarization_prompt(text: str) -> str:
    return f"""
    You are a professional text summarizer.

    Summarize the following text.
    Preserve important information.
    Do not introduce facts that aren't in the original text.

    Text:
    {text}
    """


def facts_prompt(text: str):
    return f"""
    Tell me about 5 rare facts about the following:
    {text}
    """


def rewrite_text_prompt(text: str, tone: str) -> str:
    return f"""
            Rewrite the following text in the {tone}
            Don't change the meaning of the text.
            Text:
            {text}
            """
