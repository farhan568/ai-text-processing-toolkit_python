from pydantic import BaseModel, Field
from typing import Literal


class SentimentResult(BaseModel):
    sentiment: Literal["positive", "negative", "netural"]
    confidence: float = Field(
        ge=0, le=1, description="Confidence score between 0 and 1"
    )
    explanation: str
