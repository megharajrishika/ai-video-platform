"""
Text-to-speech provider interface.

Phase 1 uses this for basic narration with a standard voice. Phase 2
extends the same interface for voice cloning by populating
`reference_audio_path` — no interface change needed.
"""

from abc import abstractmethod
from dataclasses import dataclass

from models.base import ModelProvider


@dataclass(frozen=True)
class SpeechRequest:
    text: str
    voice_id: str | None = None
    reference_audio_path: str | None = None  # used for voice cloning in Phase 2
    language: str = "en"


@dataclass(frozen=True)
class SpeechResult:
    audio_path: str
    duration_seconds: float
    provider: str


class TextToSpeechProvider(ModelProvider):
    """Interface for converting text into narration audio."""

    @abstractmethod
    def synthesize(self, request: SpeechRequest) -> SpeechResult:
        raise NotImplementedError
