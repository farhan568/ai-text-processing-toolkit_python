from pydantic import BaseModel, Field
from typing import Literal


class SentimentResult(BaseModel):
    sentiment: Literal["positive", "negative", "netural"]
    confidence: float = Field(
        ge=0, le=1, description="Confidence score between 0 and 1"
    )
    explanation: str


class RequestMetrics(BaseModel):
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    total_tokens: int | None = None
    estimated_cost: float | None = None
    latency_seconds: float


class SummarizeRequest(BaseModel):
    text: str = Field(
        min_length=10,
        description="Text to summarize",
    )


class SummarizeResponse(BaseModel):
    summary: str


class RewriteRequest(BaseModel):
    text: str = Field(
        min_length=10,
        description="Text to rewrite",
    )

    tone: Literal[
        "professional",
        "casual",
        "friendly",
        "formal",
    ] = Field(
        description="Desired rewriting tone",
    )


class RewriteResponse(BaseModel):
    rewritten_text: str
