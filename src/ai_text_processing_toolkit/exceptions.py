class AIServiceError(Exception):
    """Base exception for AI service errors."""


class AIProviderError(AIServiceError):
    """Raised when the LLM provider fails."""


class AIResponseError(AIServiceError):
    """Raised when the LLM returns an invalid response."""
