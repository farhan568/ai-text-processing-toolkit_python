import logging
import time
import uuid
from typing import TypeVar
from unittest.mock import Base

from openai import (
    APIConnectionError,
    APIStatusError,
    AsyncOpenAI,
    OpenAI,
    RateLimitError,
)
from pydantic import BaseModel
from tenacity import (
    retry,
    retry_if_exception,
    stop_after_attempt,
    wait_random_exponential,
)

from ai_text_processing_toolkit.config import get_config
from ai_text_processing_toolkit.cost_calculator import calculate_cost
from ai_text_processing_toolkit.exceptions import AIProviderError, AIResponseError
from ai_text_processing_toolkit.schemas import RequestMetrics

logger = logging.getLogger(__name__)

config = get_config()

client = OpenAI(
    api_key=config["api_key"],
    base_url=config["base_url"],
)
async_client = AsyncOpenAI(
    api_key=config["api_key"],
    base_url=config["base_url"],
)


def is_retryable_error(exc: BaseException) -> bool:
    if isinstance(exc, (RateLimitError, APIConnectionError)):
        return True

    if isinstance(exc, APIStatusError):
        return exc.status_code >= 500

    return False


def generate_response(
    prompt: str,
    request_id: str | None = None,
) -> str:
    request_id = request_id or str(uuid.uuid4())
    start_time = time.perf_counter()
    prompt_tokens = None
    completion_tokens = None
    total_tokens = None
    estimated_cost = None
    logger.info(
        "[%s] LLM request started",
        request_id,
    )
    try:
        response = _generate_resposne_with_retry(prompt)
        message = response.choices[0].message

        if not response.choices:
            raise AIResponseError("LLM provider returned no response choices.")

        if message.refusal:
            raise AIResponseError(f"LLM refused the request: {message.refusal}")

        usage = response.usage
        if usage:
            prompt_tokens = usage.prompt_tokens
            completion_tokens = usage.completion_tokens
            total_tokens = usage.total_tokens
            estimated_cost = calculate_cost(
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                input_price_per_million=1.0,
                output_price_per_million=4.0,
            )
        return response.choices[0].message.content or ""
    except (RateLimitError, APIConnectionError, APIStatusError) as exc:
        logger.exception(
            "[%s] LLM provider request failed",
            request_id,
        )
        raise AIProviderError("LLM provider request failed") from exc
    finally:
        latency = time.perf_counter() - start_time
        metrics = RequestMetrics(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            estimated_cost=estimated_cost,
            latency_seconds=latency,
        )
        logger.info(
            "[%s] LLM request metrics: %s",
            request_id,
            metrics.model_dump(),
        )


@retry(
    retry=retry_if_exception(is_retryable_error),
    wait=wait_random_exponential(multiplier=1, max=10),
    stop=stop_after_attempt(3),
    reraise=True,
)
def _generate_resposne_with_retry(prompt: str):
    logger.info("Sending request to the LLm provider")
    response = client.chat.completions.create(
        model=config["model"],
        messages=[{"role": "user", "content": prompt}],
    )
    # usage = response.usage

    # if usage:
    #     logger.info(
    #         "Token usage | prompt=%s | completion=%s | total=%s",
    #         usage.prompt_tokens,
    #         usage.completion_tokens,
    #         usage.total_tokens,
    #     )
    content = response.choices[0].message.content

    if not content:
        logger.error("The provider returned an empty response")
        raise AIProviderError("The provider returned an empty response")

    return response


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


def generate_response_stream(prompt: str):
    stream = client.chat.completions.create(
        model=config["model"],
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content


async def generate_response_stream_async(prompt: str):
    stream = await async_client.chat.completions.create(
        model=config["model"],
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )

    async for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content
