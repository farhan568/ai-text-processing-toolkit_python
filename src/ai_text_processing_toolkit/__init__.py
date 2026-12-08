from ai_text_processing_toolkit.text_service import (
    summarize_text,
    tell_facts,
    rewrite_text,
    analyze_sentiment,
)


def main() -> None:
    text = "I absolutely love this product. It works perfectly!"

    result = analyze_sentiment(text)

    print(result)
    print(result.sentiment)
    print(result.confidence)
    print(result.explanation)


main()
