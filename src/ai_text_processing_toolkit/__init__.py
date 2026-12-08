from ai_text_processing_toolkit.text_service import summarize_text


def main() -> None:
    question = "What is the capital city of punjab"
    response = summarize_text(text=question)
    print(f"Generated response: {response}")


main()
