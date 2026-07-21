"""Image generation provider interface."""

from abc import abstractmethod
from dataclasses import dataclass, field

from models.base import ModelProvider


@dataclass(frozen=True)
class ImageGenerationRequest:
    prompt: str
    negative_prompt: str | None = None
    width: int = 1024
    height: int = 1024
    reference_image_paths: list[str] = field(default_factory=list)
    seed: int | None = None


@dataclass(frozen=True)
class ImageGenerationResult:
    image_path: str
    seed_used: int | None
    provider: str


class ImageGenerationProvider(ModelProvider):
    """Interface for text-to-image (and reference-conditioned image) generation."""

    @abstractmethod
    def generate(self, request: ImageGenerationRequest) -> ImageGenerationResult:
        """Generate a single image from a prompt.

        `reference_image_paths` is used later for character consistency
        (Phase 2) — providers that don't support it yet can simply ignore it.
        """
        raise NotImplementedError
