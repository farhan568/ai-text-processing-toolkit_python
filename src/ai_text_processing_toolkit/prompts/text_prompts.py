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


def sentiment_prompt(text: str) -> str:
    return f"""
    Analyze the sentiment of the following text.

    Return a JSON object with:
    - sentiment: positive, negative, or neutral
    - confidence: a number between 0 and 1
    - explanation: a short explanation

    Only return valid JSON.

    Text:
    {text}
    """
