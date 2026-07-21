"""
Model registry — the mechanism that makes the platform model-agnostic.

Application code never imports a concrete provider directly. Instead, it
asks the registry for "the current LLM provider" / "the current image
provider" / etc., and the registry hands back whatever implementation is
currently registered. Swapping a model later means registering a new
provider at startup — nothing else in the codebase changes.
"""

from core.exceptions import ModelNotRegisteredError
from models.base import ModelProvider


class ModelRegistry:
    """Holds one active provider per model category (llm, image, video, tts, ...)."""

    def __init__(self) -> None:
        self._providers: dict[str, ModelProvider] = {}

    def register(self, category: str, provider: ModelProvider) -> None:
        """Register (or replace) the active provider for a category."""
        self._providers[category] = provider

    def get(self, category: str) -> ModelProvider:
        """Return the active provider for a category.

        Raises `ModelNotRegisteredError` if nothing has been registered
        yet, so callers get a clear error instead of a confusing KeyError.
        """
        try:
            return self._providers[category]
        except KeyError as exc:
            raise ModelNotRegisteredError(
                f"No provider registered for category '{category}'. "
                f"Registered categories: {list(self._providers)}"
            ) from exc

    def is_registered(self, category: str) -> bool:
        return category in self._providers
