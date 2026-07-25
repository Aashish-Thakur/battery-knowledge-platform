from __future__ import annotations


class LLMClientError(Exception):
    """Base exception for all LLM client errors."""


class LLMConnectionError(LLMClientError):
    """Raised when the LLM server cannot be reached."""


class LLMTimeoutError(LLMClientError):
    """Raised when an LLM request times out."""


class LLMRequestError(LLMClientError):
    """Raised when the LLM server returns an HTTP error response."""


class ExampleValidationError(Exception):
    """Raised when a generated example fails validation."""

class ResponseParsingError(Exception):
    ...