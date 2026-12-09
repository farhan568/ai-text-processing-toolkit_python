import logging

from ai_text_processing_toolkit.text_service import (
    summarize_text,
    tell_facts,
    rewrite_text,
    analyze_sentiment,
)
from ai_text_processing_toolkit.logging_config import setup_logging

setup_logging()

logger = logging.getLogger(__name__)


def main() -> None:
    text = "finger"
    result = tell_facts(topic=text)
    print(result)


main()
