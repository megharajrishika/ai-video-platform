"""
Base interfaces for the model abstraction layer.

Every AI capability in the platform (LLM, image generation, video
generation, text-to-speech, ...) is accessed through an abstract interface
defined in this package — application code never calls a concrete
SDK/model directly. Concrete providers (e.g. "Qwen3-32B via a local
endpoint") are plugged in later without touching any calling code.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass(frozen=True)
class ModelInfo:
    """Metadata describing a concrete model provider.

    Every provider implementation exposes this so the rest of the system
    (logging, UI, cost tracking) can identify what actually generated a
    piece of content, without hardcoding provider names anywhere.
    """

    name: str
    version: str
    category: str
    extra: dict = field(default_factory=dict)


class ModelProvider(ABC):
    """Common base class for every model provider in the system."""

    @property
    @abstractmethod
    def info(self) -> ModelInfo:
        """Return metadata identifying this provider."""
        raise NotImplementedError

    @abstractmethod
    def health_check(self) -> bool:
        """Return True if the provider is reachable and ready to serve requests."""
        raise NotImplementedError
