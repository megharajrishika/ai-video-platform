"""Video generation provider interface (text-to-video and image-to-video)."""

from abc import abstractmethod
from dataclasses import dataclass

from models.base import ModelProvider


@dataclass(frozen=True)
class TextToVideoRequest:
    prompt: str
    duration_seconds: float = 4.0
    width: int = 1280
    height: int = 720
    seed: int | None = None


@dataclass(frozen=True)
class ImageToVideoRequest:
    image_path: str
    prompt: str | None = None
    duration_seconds: float = 4.0
    seed: int | None = None


@dataclass(frozen=True)
class VideoGenerationResult:
    video_path: str
    duration_seconds: float
    provider: str


class VideoGenerationProvider(ModelProvider):
    """Interface for generating video clips from text or a starting image."""

    @abstractmethod
    def text_to_video(self, request: TextToVideoRequest) -> VideoGenerationResult:
        raise NotImplementedError

    @abstractmethod
    def image_to_video(self, request: ImageToVideoRequest) -> VideoGenerationResult:
        raise NotImplementedError
