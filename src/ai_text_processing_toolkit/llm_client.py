from typing import TypeVar
from unittest.mock import Base
from pydantic import BaseModel
from openai import (
    OpenAI,
    APIConnectionError,
    APIStatusError,
    RateLimitError,
)
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_random_exponential,
    retry_if_exception,
)
from ai_text_processing_toolkit.config import get_config

from ai_text_processing_toolkit.exceptions import AIResponseError

from ai_text_processing_toolkit.exceptions import AIProviderError
import logging
import time

logger = logging.getLogger(__name__)

config = get_config()

client = OpenAI(
    api_key=config["api_key"],
    base_url=config["base_url"],
)


def is_retryable_error(exc: BaseException) -> bool:
    if isinstance(exc, (RateLimitError, APIConnectionError)):
        return True

    if isinstance(exc, APIStatusError):
        return exc.status_code >= 500

    return False


def generate_response(prompt: str) -> str:
    start_time = time.perf_counter()
    try:
        return _generate_resposne_with_retry(prompt)
    except (RateLimitError, APIConnectionError, APIStatusError) as exc:
        logger.exception("LLM provider request failed")
        raise AIProviderError("LLM provider request failed") from exc
    finally:
        duration = time.perf_counter() - start_time
        logger.info("Total LLM operation duration: %.2f seconds", duration)


@retry(
    retry=retry_if_exception(is_retryable_error),
    wait=wait_random_exponential(multiplier=1, max=10),
    stop=stop_after_attempt(3),
    reraise=True,
)
def _generate_resposne_with_retry(prompt: str) -> str:
    logger.info("Sending request to the LLm provider")
    response = client.chat.completions.create(
        model=config["model"],
        messages=[{"role": "user", "content": prompt}],
    )
    content = response.choices[0].message.content

    if not content:
        logger.error("The provider returned an empty response")
        raise AIProviderError("The provider returned an empty response")

    return content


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
        raise AIResponseError("Empty structured response")

    return parsed
