"""
Application-wide exception hierarchy.

A common base (`AppError`) lets the FastAPI exception handler in
backend/main.py catch every application-raised error in one place and
convert it into a consistent JSON response, while still letting callers
catch specific subclasses when they need to.
"""


class AppError(Exception):
    """Base class for all application-raised errors."""

    def __init__(self, message: str, *, details: dict | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}


class ConfigurationError(AppError):
    """Raised when required configuration is missing or invalid."""


class ModelProviderError(AppError):
    """Raised when a model provider (LLM, image, video, TTS, ...) fails."""


class ModelNotRegisteredError(AppError):
    """Raised when code asks the registry for a provider that isn't registered."""


class PipelineError(AppError):
    """Raised when a pipeline stage fails to execute."""


class StorageError(AppError):
    """Raised when reading from or writing to a storage backend fails."""
